from __future__ import annotations

import inspect
from argparse import ArgumentError
from typing import IO, Any, Union

from .enums.messages import MessagesEnum
from .enums.others import FilesMetadata, LogType
from .utils.files_manager import FileManager
from .utils.utils import Utils

__version__ = "0.2.0.2"
__author__ = "tutosrive"
current_path: str = FileManager.get_abs_dir(__file__)


class Logger:
    def __init__(
            self,
            log_file_name: str = FilesMetadata.DEFAULT_LOG,
            env_file: str = FilesMetadata.DEFAULT_ENV,
            encoding: str = FilesMetadata.DFT_ENCODING,
            is_debug: bool = True,
    ) -> None:
        Utils().set_is_debug_mode(is_debug=is_debug)
        self.__self_info()
        Utils.tmp_print_bg(MessagesEnum.WARN_ENV, LogType.WARN)
        self.log_file_name: str = log_file_name
        self.__encoding: str = encoding
        self.__env_file: str = env_file
        self.caller_script = FileManager.get_abs_dir(
            inspect.currentframe().f_back.f_code.co_filename
        )
        self.path: str = (
            f"{self.caller_script}/{self.log_file_name}"
            if (log_file_name == FilesMetadata.DEFAULT_LOG)
            else FileManager.get_abs_path(log_file_name)
        )
        self.file: Union[IO, None] = self.__open()

    @Utils.show_info_to_user(msg=MessagesEnum.MSG_DOCS, justa_start=True)
    def __self_info(self) -> None:
        pass

    @Utils.show_info_to_user(msg=MessagesEnum.MSG_OPEN_FILE)
    def __open(self) -> Union[IO, None]:
        try:
            return FileManager.open_file(self.path)
        except FileNotFoundError as e:
            Utils.internal_log(current_path, e)
            return None

    @Utils.show_info_to_user(msg=MessagesEnum.MSG_CLOSE_FILE)
    def close(self) -> bool:
        if type(self.file) == IO and not self.file.closed:
            self.file.close()
            return True
        return False

    @Utils.show_info_to_user(msg=MessagesEnum.MSG_LOG_INFO)
    def log(self, msg: Any, log_type: LogType = LogType.INFO) -> None:
        self.__write(msg, log_type)

    @Utils.show_info_to_user(msg=MessagesEnum.MSG_LOG_EXPT)
    def log_e(self, e: Exception) -> None:
        try:
            trace: dict = Utils.catch_traceback(e)
            msg: str = (
                f"Exception: {e.__class__.__name__} | File: "
                f"{trace.get('path')} | ErrorLine: {trace.get('line')} | "
                f"Message: {e}"
            )
            self.__write(msg, LogType.ERROR)
        except ValueError as err:
            Utils.internal_log(current_path, err)
        except ArgumentError as err:
            Utils.internal_log(current_path, err)

    @Utils.show_info_to_user(msg=MessagesEnum.MSG_LOG_ENCRYPT)
    @Utils.is_crypt_available
    def log_crypt(self, msg: Any, log_type: LogType = LogType.INFO, **kwargs) -> None:
        try:
            if not kwargs["encrypt_data"]:
                raise ArgumentError(MessagesEnum.MSG_TRY_AGAIN)
            __file: str = Utils.format_filename_to_env(self.log_file_name)
            __msg: str = Utils.format_msg(msg, log_type)
            __encrypted: str = kwargs["encrypt_data"](
                filename=__file,
                encoding=self.__encoding,
                msg=__msg,
                env_file=self.__env_file,
            )
            if self.file:
                self.file.writelines([f"{__encrypted}\n"])
            else:
                raise FileNotFoundError(f"Make sure that {self.path} exists")
        except FileNotFoundError as e:
            Utils.internal_log(current_path, e)
        except ArgumentError as e:
            Utils.internal_log(current_path, e)
        except ValueError as e:
            Utils.internal_log(current_path, e)

    @Utils.show_info_to_user(msg=MessagesEnum.MSG_LOG_DECRYPT)
    @Utils.is_crypt_available
    def log_decrypt_msg(self, msg: str, decrypt_file_name: str, **kwargs) -> None:
        from cryptography.fernet import InvalidToken
        __line_number: int = (
            kwargs["line"] if kwargs and kwargs.__contains__("line") else 0
        )
        try:
            if not kwargs["decrypt_data"]:
                raise ArgumentError(MessagesEnum.MSG_TRY_AGAIN)
            __decrypted: str = kwargs["decrypt_data"](
                filename=self.log_file_name,
                encoding=self.__encoding,
                msg=msg,
                env_file=self.__env_file,
            )
            __decrypted_file: str = FileManager.get_abs_path(decrypt_file_name)
            __decrypted = Utils.format_double_newline(__decrypted)
            FileManager.write_plain_text_lines(__decrypted_file, [__decrypted])
        except InvalidToken:
            __msg: str = MessagesEnum.MSG_CRYPT_INVT.replace(
                "{line}", f"{__line_number}"
            )
            Utils.tmp_print(__msg, LogType.ERROR)
        except ArgumentError as e:
            Utils.internal_log(current_path, e)
        except ValueError as e:
            Utils.internal_log(current_path, e)

    @Utils.show_info_to_user(msg=MessagesEnum.MSG_LOG_DECRYPT_F)
    @Utils.is_crypt_available
    def log_decrypt_file(
            self,
            decrypt_file_name: str,
            encrypted_file: Union[str, None] = None,
            **kwargs
    ) -> None:
        __decrypted: list[str] = []
        __line_number: int = -1
        __decrypted_file: str = FileManager.get_abs_path(decrypt_file_name)
        __encrypted_filename: str = (
            encrypted_file if encrypted_file else (self.log_file_name)
        )
        __encrypted_file: Union[IO, None] = FileManager.open_file(
            FileManager.get_abs_path(__encrypted_filename), mode="r"
        )
        try:
            if not kwargs["decrypt_data"]:
                raise ArgumentError(MessagesEnum.MSG_TRY_AGAIN)
            if not __encrypted_file:
                raise FileNotFoundError(
                    f"Make sure that the file {__encrypted_filename} exists!"
                )
            __encrypted_data: list[str] = __encrypted_file.readlines()
            for i, _line in enumerate(__encrypted_data):
                __line: str = _line
                __line_number = i + 1
                if Utils.is_line_encrypted(__line):
                    self.log_decrypt_msg(
                        msg=__line,
                        decrypt_file_name=__decrypted_file,
                        line=__line_number,
                    )
                else:
                    FileManager.write_plain_text_lines(__decrypted_file, [__line])
        except ArgumentError as e:
            Utils.internal_log(current_path, e)
        except ValueError as e:
            Utils.internal_log(current_path, e)
        finally:
            if __encrypted_file:
                __encrypted_file.close()

    def __write(self, msg: str, log_type: LogType = LogType.INFO) -> None:
        # Feature: Files logs list to close all in just one call
        try:
            if self.file:
                self.file.writelines([f"{Utils.format_msg(msg, log_type)}\n"])
            else:
                raise FileNotFoundError(MessagesEnum.MSG_EXPT_FILE_READY)
        except FileNotFoundError as e:
            Utils.internal_log(current_path, e)
        except ValueError as e:
            Utils.internal_log(current_path, e)
