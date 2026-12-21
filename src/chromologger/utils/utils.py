from __future__ import annotations

import dataclasses
import os
from datetime import datetime
from pathlib import Path
from typing import Callable, Union

from chromolog import Print

from chromologger.enums.messages import MessagesEnum
from chromologger.enums.others import FilesMetadata, LogType
from chromologger.utils.dates import Dates
from chromologger.utils.files_manager import FileManager

p = Print()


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
            'path': trace_back[-1][0]  # File path
        }

    @staticmethod
    def internal_log(path: str, e: Exception) -> None:
        try:
            trace: dict = Utils.catch_traceback(e)
            __log_file_intern: str = FileManager.join_paths(path,
                FilesMetadata.DEFAULT_LOG)
            p.err(f'Check this file: {__log_file_intern}')
            FileManager.write_plain_text_file(
                __log_file_intern,
                f'[ERROR][{Dates.now_date()}] | Exception: {e.__class__.__name__} | '
                f'File: {trace.get("path")} | ErrorLine: {trace.get("line")} | '
                f'Message: {e}\n'
            )
        except FileNotFoundError as err: p.exc(err)
        except TypeError as err: p.exc(err)
        except SyntaxError as err: p.exc(err)

    @staticmethod
    def get_env_password(filename: str,
            encoding: str = FilesMetadata.DFT_ENCODING
    ) -> bytes:
        from cryptography.fernet import Fernet
        __env_pass: Union[str, None] = os.getenv(f'LOG_FILE_ENCRYPT_PASS_{filename}')
        __pass: bytes
        if not __env_pass: __pass = Fernet.generate_key()
        else: __pass = __env_pass.encode(encoding)
        return __pass

    @staticmethod
    def set_env_key(
            dotenv_path: str,
            key_to_set: str,
            value_to_set: str,
            encoding: str
    ):
        from dotenv import set_key
        if not os.getenv(key_to_set): set_key(
            dotenv_path=dotenv_path,
            key_to_set=key_to_set,
            value_to_set=value_to_set,
            encoding=encoding,
            quote_mode='never'
        )

    @staticmethod
    def format_msg(msg: str, log_type: LogType) -> str:
        __date: datetime = Dates.now_date()
        return f'[{log_type.upper()}][{__date}] - {msg}'

    @staticmethod
    def is_crypt_available(callback: Callable) -> Callable:
        def wrapper(*args, **kwargs) -> Union[Callable, None]:
            try:
                import importlib.util
                exist_cp, exist_dot = (importlib.util.find_spec('cryptography'),
                                       importlib.util.find_spec(
                                           'dotenv'))
                if not exist_cp: raise ModuleNotFoundError(
                    MessagesEnum.MSG_WARN_CRYPT_MISSING_PACKAGE_CRYPT)
                if not exist_dot: raise ModuleNotFoundError(
                    MessagesEnum.MSG_WARN_CRYPT_MISSING_PACKAGE_DOT)
                from chromologger.encription.encrypt import decrypt_data, encrypt_data
                __kwargs = {**kwargs, 'encrypt_data': encrypt_data,
                            'decrypt_data': decrypt_data}
                return callback(*args, **__kwargs)
            except ModuleNotFoundError as err:
                Utils.tmp_print_bg(f'{err.__str__()}', LogType.ERROR)
                raise ModuleNotFoundError(err.__str__())

        return wrapper

    @staticmethod
    def format_filename_to_env(filename: str) -> str:
        __file = Path(filename)
        return __file.name.removesuffix(__file.suffix).replace('-', '_').replace(
            '.',
            '_'
        )

    @staticmethod
    def show_info_to_user(msg: str, justa_start: bool = False) -> Callable:
        def decorator(callback: Callable) -> Callable:
            def wrapper(*args, **kwargs) -> Callable:
                if Utils.get_is_debug_mode(): p.inf(f'[START] {msg}')
                result = callback(*args, **kwargs)
                if Utils.get_is_debug_mode() and not justa_start: p.inf(
                    f'[ END ] {msg}'
                )
                return result

            return wrapper

        return decorator

    @staticmethod
    def format_double_newline(string: str) -> str: return f'{string}\n'.replace('\n\n',
        '\n')

    @staticmethod
    def is_line_encrypted(line: str) -> bool:
        __is_encrypted: bool = True
        for t in LogType:
            if line.startswith(f'[{t.upper()}]'): __is_encrypted = False
        return __is_encrypted

    @staticmethod
    def tmp_print(msg: str, type_msg: LogType = LogType.INFO) -> None:
        __msg: str = f'{[type_msg.upper()]} {msg}'.replace('\'', '')
        if type_msg is LogType.ERROR: p.err(__msg)
        elif type_msg is LogType.SUCCESS: p.suc(__msg)
        elif type_msg in [LogType.TEST, LogType.WARN]: p.warn(__msg)
        else: p.inf(__msg)

    @staticmethod
    def tmp_print_bg(msg: str, type_msg: LogType = LogType.INFO) -> None:
        __msg: str = f'{[type_msg.upper()]} {msg}'.replace('\'', '')
        if type_msg is LogType.ERROR: p.err_bg(__msg)
        elif type_msg is LogType.SUCCESS: p.suc_bg(__msg)
        elif type_msg in [LogType.TEST, LogType.WARN]: p.warn_bg(__msg)
        else: p.inf_bg(__msg)
