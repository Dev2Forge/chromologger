import unicodedata
from typing import Union

from cryptography.fernet import Fernet
from dotenv import load_dotenv

from chromologger.enums.others import FilesMetadata
from chromologger.utils.files_manager import FileManager
from chromologger.utils.utils import Utils


class Encrypt:
    def __init__(
            self,
            log_file_name: str,
            env_file: str = FilesMetadata.DEFAULT_ENV,
            env_encoding: str = FilesMetadata.DFT_ENCODING
    ) -> None:
        self.__env_path: str = FileManager.get_abs_path(env_file)
        self.__log_file_name: str = Utils.format_filename_to_env(log_file_name.upper())
        load_dotenv(dotenv_path=self.__env_path, encoding=env_encoding, verbose=True)
        self.__key: bytes = Utils.get_env_password(self.__log_file_name, env_encoding)
        self.__encryptor = Fernet(self.__key)
        Utils.set_env_key(
            dotenv_path=self.__env_path,
            key_to_set=f'LOG_FILE_ENCRYPT_PASS_{self.__log_file_name}',
            value_to_set=self.__key.decode(env_encoding),
            encoding=env_encoding
        )

    def encrypt_file(self,
            msg: str,
            encoding: str = FilesMetadata.DFT_ENCODING
    ) -> bytes:
        __formated_msg = unicodedata.normalize('NFC', msg)
        return self.__encryptor.encrypt(data=__formated_msg.encode(encoding=encoding))

    def decrypt_file(self, data: Union[str, bytes]) -> bytes:
        return self.__encryptor.decrypt(token=data)


def encrypt_data(
        filename: str,
        encoding: str,
        msg: str,
        env_file: str = FilesMetadata.DFT_ENCODING
) -> str:
    __instance: Encrypt = Encrypt(
        log_file_name=filename,
        env_file=env_file,
        env_encoding=encoding
    )
    __encoded: bytes = __instance.encrypt_file(msg, encoding)
    return __encoded.decode(encoding=encoding)


def decrypt_data(
        filename: str,
        encoding: str,
        msg: str,
        env_file: str = FilesMetadata.DFT_ENCODING
) -> str:
    __instance: Encrypt = Encrypt(
        log_file_name=filename,
        env_file=env_file,
        env_encoding=encoding
    )
    __decoded: bytes = __instance.decrypt_file(msg)
    return __decoded.decode(encoding=encoding)
