# v0.2.0.pre1
"""chromologger - Advanced logging module for Python.

This module provides a complete and easy-to-use solution for logging...
in Python applications. Allows to create structured records with timestamps
accurate, automatic exception handling and organized log files.

Main features:
    - Automatic logging with timestamps
    - Intelligent exception handling with traceback
    - Log files organized by type
    - Integration with chromolog for colored output
    - Automatic management of file paths
    - Internal records for debug of the module itself

Requirements:
    - chromolog==0.2.5 (For colorized output on console)

Version:
    - v0.2.0.pre1: Add feature to encrypt logs to sensitive data

Example:
    >>> from chromologger import Logger
    >>> logger = Logger('my_app.log')
    >>> logger.log('App started successfully')
    >>> try:
    ...     result = 10 / 0
    ... except Exception as e:
    ...     logger.log_e(e)
    >>> logger.close()

Visit: [chromologger](https://docs.dev2forge.is-a.software/chromologger)

@author tusrive
@version 0.2.0.pre1
@since 2024
"""
# TODO: Allow to user modify key generation params
import inspect
from typing import Union, IO, Any
from chromolog import Print
from .utils.files_manager import FileManager
from .utils.utils import Utils, log_types

__version__ = "0.2.0.pre1"
__author__ = "tutosrive"
current_path: str = FileManager.get_abs_dir(__file__)

class Logger:
    def __init__(self, log_file_name: str = 'log.log', env_file: str = '.env.example', encoding: str = 'utf-8', is_debug: bool = True) -> None:
        Utils().set_is_debug_mode(is_debug=is_debug)
        self.__self_info()
        Print().warn_bg('If you install "chromologger[crypt]", PLEASE keep your ".env" with backup always, if you lost it, NEVER COULD RECOVERY YOUR ENCRYPTED LOGS. NEVER!!!')
        self.log_file_name: str = log_file_name
        self.__encoding: str = encoding
        self.__env_file: str = env_file
        self.caller_script = FileManager.get_abs_dir(inspect.currentframe().f_back.f_code.co_filename)
        self.path: str = f'{self.caller_script}/{self.log_file_name}' if log_file_name == 'log.log' else FileManager.get_abs_path(log_file_name)
        self.file: Union[IO, None] = self.__open()

    @Utils.show_info_to_user(msg='Check https://docs.dev2forge.is-a.software/chromologger/ for docs', justa_start=True)
    def __self_info(self) -> None: pass

    @Utils.show_info_to_user(msg='Opening log file')
    def __open(self) -> Union[IO, None]:
        try:
            return FileManager.open_file(self.path)
        except FileNotFoundError as e:
            Utils.internal_log(current_path, e)
            return None

    @Utils.show_info_to_user(msg='Closing log file')
    def close(self) -> bool:
        if type(self.file) == IO and not self.file.closed:
            self.file.close()
            return True
        return False

    @Utils.show_info_to_user(msg='Logging info')
    def log(self, msg: Any) -> None: self.__write(msg)

    @Utils.show_info_to_user(msg='Logging exception')
    def log_e(self, e: Exception) -> None:
        try:
            trace: dict = Utils.catch_traceback(e)
            msg: str = f'Exception: {e.__class__.__name__} | File: {trace.get("path")} | ErrorLine: {trace.get("line")} | Message: {e}'
            self.__write(msg, 'error')
        except Exception as e: Utils.internal_log(current_path, e)

    @Utils.show_info_to_user(msg='Encrypting message')
    @Utils.is_crypt_available
    def log_crypt(self, msg: Any, log_type: log_types = 'info', **kwargs) -> None:
        try:
            if not kwargs['encrypt_data']: raise Exception('Try call again')
            __file: str = Utils.format_filename_to_env(self.log_file_name)
            __msg: str = Utils.format_msg(msg, log_type)
            __encrypted: str = kwargs['encrypt_data'](filename=__file, encoding=self.__encoding, msg=__msg, env_file=self.__env_file)
            if self.file: self.file.writelines([f'{__encrypted}\n'])
            else: raise FileNotFoundError(f'Make sure that {self.path} exists')
        except Exception as e: Utils.internal_log(current_path, e)

    @Utils.show_info_to_user(msg='Decrypting message')
    @Utils.is_crypt_available
    def log_decrypt_msg(self, msg: str, decrypt_file_name: str, **kwargs) -> None:
        try:
            if not kwargs['decrypt_data']: raise Exception('Try call again')
            __decrypted: str = kwargs['encrypt_data'](filename=self.log_file_name, encoding=self.__encoding, msg=msg, env_file=self.__env_file)
            __decrypted_file: str = FileManager.get_abs_path(decrypt_file_name)
            __decrypted = f'{__decrypted}\n'.replace('\n\n', '\n')
            FileManager.write_plain_text_lines(__decrypted_file, [__decrypted])
        except Exception as e: Utils.internal_log(current_path, e)

    @Utils.show_info_to_user(msg='Decrypting file')
    @Utils.is_crypt_available
    def log_decrypt_file(self, decrypt_file_name: str, encrypted_file: Union[str, None] = None, **kwargs) -> None:
        __decrypted: list[str] = []
        __decrypted_file: str = FileManager.get_abs_path(decrypt_file_name)
        __encrypted_filename: str = encrypted_file if encrypted_file else self.log_file_name
        __encrypted_file: Union[IO, None] = FileManager.open_file(FileManager.get_abs_path(__encrypted_filename), mode='r')
        try:
            if not kwargs['decrypt_data']: raise Exception('Try call again')
            if not __encrypted_file: raise FileNotFoundError(f'Make sure that the file {__encrypted_filename} exists!')
            __encrypted_data: list[str] = __encrypted_file.readlines()
            for line in __encrypted_data:
                __line: str = line
                if not line.startswith('['): __line = kwargs['decrypt_data'](filename=__encrypted_filename, encoding=self.__encoding, msg=line, env_file=self.__env_file)
                __decrypted.append(f'{__line}\n'.replace('\n\n', '\n'))
            FileManager.write_plain_text_lines(__decrypted_file, __decrypted, mode='w')
        except Exception as e: Utils.internal_log(current_path, e)
        finally:
            if __encrypted_file: __encrypted_file.close()

    def __write(self, msg: str, log_type: log_types = 'info') -> None:
        # Feature: Files logs list to close all in just one call
        try:
            if self.file: self.file.writelines([f'{Utils.format_msg(msg, log_type)}\n'])
            else: raise Exception("Check that the file is already to write")
        except Exception as e: Utils.internal_log(current_path, e)
