import os
from base64 import urlsafe_b64decode

import unicodedata
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
from dotenv import load_dotenv, set_key
from chromologger.utils.files_manager import FileManager
from chromologger.utils.utils import Utils

class Encrypt:
    def __init__(self, log_file_name:str, env_file: str = '.env.example', env_encoding: str = 'utf-8') -> None:
        self.__env_path: str = FileManager.get_abs_path(env_file)
        self.__log_file_name: str = log_file_name.upper()
        load_dotenv(dotenv_path=self.__env_path, encoding=env_encoding, verbose=True)
        # self.__password: bytes = self.__env_password.encode(env_encoding)
        # self.__salt: bytes = os.urandom(16)
        # self.__kdf = Argon2id(salt=self.__salt, length=32, iterations=2, lanes=1, memory_cost=19456)
        # self.__key = urlsafe_b64decode(self.__kdf.derive(self.__password))
        self.__key: bytes = Utils.get_env_password(self.__log_file_name, env_encoding)
        print(f'{self.__key=}')
        self.__encryptor = Fernet(self.__key)
        Utils.set_env_key(dotenv_path=self.__env_path, key_to_set=f'LOG_FILE_ENCRYPT_PASS_{self.__log_file_name}', value_to_set=self.__key.decode(env_encoding), encoding=env_encoding)

    def encrypt_file(self, msg: str, encoding: str = 'utf-8') -> bytes:
        __formated_msg = unicodedata.normalize('NFC', msg)
        return self.__encryptor.encrypt(data=__formated_msg.encode(encoding=encoding))

    def decrypt_file(self, data: str | bytes):
        return self.__encryptor.decrypt(token=data)
