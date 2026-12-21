from enum import StrEnum


class LogType(StrEnum):
    INFO = 'info'
    ERROR = 'error'
    WARN = 'warn'
    SUCCESS = 'success'
    RESULT = 'result'
    TEST = 'test'


class FilesMetadata(StrEnum):
    DFT_ENCODING = 'utf-8'
    DEFAULT_LOG = 'log.log'
    DEFAULT_ENV = '.env.example'


