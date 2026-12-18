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
    - v0.2.0.pre1: Add feature to encrypt logs to sensity data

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
import inspect
from datetime import datetime
from typing import Optional, Union, IO, Any
from .utils.dates import Dates
from .utils.files_manager import FileManager
from chromolog import Print
from .utils.utils import Utils

__version__ = "0.2.0.pre1"
__author__ = "tutosrive"
current_path: str = FileManager.get_abs_dir(__file__)
printer_chromolog: Print = Print()
printer_chromolog.inf('https://docs.dev2forge.is-a.software/chromologger/ for docs')

class Logger:
    def __init__(self, log_file_name: str = 'log.log') -> None:
        self.log_file_name: str = log_file_name
        self.caller_script = FileManager.get_abs_dir(inspect.currentframe().f_back.f_code.co_filename)
        self.path: str = f'{self.caller_script}/{self.log_file_name}' if log_file_name == 'log.log' else FileManager.get_abs_path(log_file_name)
        printer_chromolog.inf(f'{self.path=}')
        self.file: Union[IO, None] = self.__open()
    
    def __open(self) -> Union[IO, None]:
        try:
            return FileManager.open_file(self.path)
        except FileNotFoundError as e:
            Utils.internal_log(current_path, e)
            return None

    def close(self) -> bool:
        if type(self.file) == IO:
            self.file.close()
            return True
        return False

    def log(self, msg: Any) -> None:
        self.__write(msg)
        printer_chromolog.inf(f'Log writen to: {self.path}')
    
    def log_e(self, e: Exception) -> None:
        try:
            trace: dict = Utils.catch_traceback(e)
            msg: str = f'Exception: {e.__class__.__name__} | File: {trace.get("path")} | ErrorLine: {trace.get("line")} | Message: {e}'
            self.__write(msg, 'error')
        except Exception as e: Utils.internal_log(current_path, e)

    def __write(self, msg: str, log_type: Optional[str] = 'info') -> None:
        # TODO: Implementar soporte para múltiples archivos de log simultáneos
        # Feature: Mantener una lista de archivos abiertos para cerrarlos apropiadamente
        try:
            __date: datetime = Dates.now_date()
            if self.file: self.file.writelines([f'[{log_type.upper()}][{__date}] - {msg}\n'])
            else: Utils.internal_log(current_path, Exception("Check that the file is already to write"))
        except Exception as e: Utils.internal_log(current_path, e)

def test_main():
    from .encription.encrypt import Encrypt
    file_w = FileManager.open_file(file_relative_path='./logs/encryption.log', mode='a')
    original_data = 'this is a sample test for encryption'
    original_data2 = 'this is a sample test for encryption'
    encryptor = Encrypt(log_file_name='encryption')
    encrypted = encryptor.encrypt_file(original_data)
    encrypted2 = encryptor.encrypt_file(original_data2)
    if file_w: file_w.writelines(f"{encrypted.decode('utf-8')}\n")
    if file_w: file_w.writelines(f"{encrypted2.decode('utf-8')}\n")
    file_r2 = FileManager.open_file(file_relative_path='./logs/encryption.log', mode='r')
    encrypted_read = file_r2.read()
    print(f'{original_data=}')
    print(f'{encrypted=}')
    print(f'{encrypted_read=}')
    file_w.close()
    encryptor2 = Encrypt(log_file_name='encryption')
    read_after_close = FileManager.open_file(file_relative_path='./logs/encryption.log', mode='r').readlines()
    dc_after_close = ''
    for line in read_after_close:
        dc_after_close += f" | {encryptor2.decrypt_file(line).decode('utf-8')}"
    print(f'{dc_after_close=}')
    file_r2.close()
