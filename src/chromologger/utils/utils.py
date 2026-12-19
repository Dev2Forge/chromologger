import os
from pathlib import Path
from typing import Union, Callable
from chromolog import Print
from cryptography.fernet import Fernet
from dotenv import set_key
from datetime import datetime
from chromologger.utils.dates import Dates
from chromologger.utils.files_manager import FileManager

class Utils:
    @staticmethod
    def catch_traceback(e: Exception):
        import traceback
        trace_back = traceback.extract_tb(e.__traceback__)
        return {
            'line': trace_back[-1][1],  # Line error
            'path': trace_back[-1][0]   # File path
        }

    @staticmethod
    def internal_log(path: str, e: Exception) -> None:
        printer_chromolog: Print = Print()
        try:
            trace: dict = Utils.catch_traceback(e)
            __log_file_intern: str = FileManager.join_paths(path, 'log.log')
            printer_chromolog.err(f'Check this file: {__log_file_intern}')
            FileManager.write_plain_text_file(
                __log_file_intern,
                f'[ERROR][{Dates.now_date()}] | Exception: {e.__class__.__name__} | File: {trace.get("path")} | ErrorLine: {trace.get("line")} | Message: {e}\n'
            )
        except FileNotFoundError as e: printer_chromolog.exc(e)
        except TypeError as e: printer_chromolog.exc(e)
        except SyntaxError as e: printer_chromolog.exc(e)

    @staticmethod
    def get_env_password(filename: str, encoding: str = 'utf-8') -> bytes:
        __env_pass: Union[str, None] = os.getenv(f'LOG_FILE_ENCRYPT_PASS_{filename}')
        print(f'{__env_pass=}')
        __pass: bytes
        if not __env_pass: __pass = Fernet.generate_key()
        else: __pass = __env_pass.encode(encoding)
        return __pass

    @staticmethod
    def set_env_key(dotenv_path: str, key_to_set: str, value_to_set: str, encoding: str):
        if not os.getenv(key_to_set): set_key(dotenv_path=dotenv_path, key_to_set=key_to_set, value_to_set=value_to_set, encoding=encoding, quote_mode='never')

    @staticmethod
    def format_msg(msg: str, log_type: str) -> str:
        __date: datetime = Dates.now_date()
        return f'[{log_type.upper()}][{__date}] - {msg}'

    @staticmethod
    def is_crypt_available(callback: Callable) -> Callable:
        def wrapper(*args, **kwargs) -> Callable:
            try:
                import cryptography;import dotenv
                return callback(*args, **kwargs)
            except ImportError: raise Exception("Please install 'chromologger[crypt]' to access to encryption capacity!")
        return wrapper

    @staticmethod
    def format_filename_to_env(filename: str) -> str:
        __file = Path(filename)
        return __file.name.removesuffix(__file.suffix).replace('-', '_').replace('.', '_')
