import dataclasses
import os
from pathlib import Path
from typing import Union, Callable, Literal
from chromolog import Print
from datetime import datetime
from chromologger.utils.dates import Dates
from chromologger.utils.files_manager import FileManager

p = Print()
log_types = Literal['info', 'error', 'warn', 'success', 'result', 'test']

@dataclasses.dataclass
class Utils:
    # TODO: Make debud by levels (verbose, debug, info, etc)
    is_debug_mode: bool = True

    @classmethod
    def set_is_debug_mode(cls, is_debug: bool) -> None: cls.is_debug_mode = is_debug

    @classmethod
    def get_is_debug_mode(cls) -> bool: return cls.is_debug_mode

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
        try:
            trace: dict = Utils.catch_traceback(e)
            __log_file_intern: str = FileManager.join_paths(path, 'log.log')
            p.err(f'Check this file: {__log_file_intern}')
            FileManager.write_plain_text_file(
                __log_file_intern,
                f'[ERROR][{Dates.now_date()}] | Exception: {e.__class__.__name__} | File: {trace.get("path")} | ErrorLine: {trace.get("line")} | Message: {e}\n'
            )
        except FileNotFoundError as e: p.exc(e)
        except TypeError as e: p.exc(e)
        except SyntaxError as e: p.exc(e)

    @staticmethod
    def get_env_password(filename: str, encoding: str = 'utf-8') -> bytes:
        from cryptography.fernet import Fernet
        __env_pass: Union[str, None] = os.getenv(f'LOG_FILE_ENCRYPT_PASS_{filename}')
        __pass: bytes
        if not __env_pass: __pass = Fernet.generate_key()
        else: __pass = __env_pass.encode(encoding)
        return __pass

    @staticmethod
    def set_env_key(dotenv_path: str, key_to_set: str, value_to_set: str, encoding: str):
        from dotenv import set_key
        if not os.getenv(key_to_set): set_key(dotenv_path=dotenv_path, key_to_set=key_to_set, value_to_set=value_to_set, encoding=encoding, quote_mode='never')

    @staticmethod
    def format_msg(msg: str, log_type: log_types) -> str:
        __date: datetime = Dates.now_date()
        return f'[{log_type.upper()}][{__date}] - {msg}'

    @staticmethod
    def is_crypt_available(callback: Callable) -> Callable:
        def wrapper(*args, **kwargs) -> Union[Callable, None]:
            try:
                import cryptography;import dotenv
                from chromologger.encription.encrypt import encrypt_data, decrypt_data
                kwargs = {**kwargs, 'encrypt_data': encrypt_data, 'decrypt_data': decrypt_data}
                return callback(*args, **kwargs)
            except ModuleNotFoundError:
                __msg: str = "Please install 'chromologger[crypt]' to access to encryption capacity!"
                p.err_bg(__msg)
                raise ModuleNotFoundError(__msg)
        return wrapper

    @staticmethod
    def format_filename_to_env(filename: str) -> str:
        __file = Path(filename)
        return __file.name.removesuffix(__file.suffix).replace('-', '_').replace('.', '_')

    @staticmethod
    def show_info_to_user(msg: str, justa_start: bool = False) -> Callable:
        def decorator(callback: Callable) -> Callable:
            def wrapper(*args, **kwargs) -> Callable:
                if Utils.get_is_debug_mode(): p.inf(f'[START] {msg}')
                result = callback(*args, **kwargs)
                if Utils.get_is_debug_mode() and not justa_start: p.inf(f'[ END ] {msg}')
                return result
            return wrapper
        return decorator
