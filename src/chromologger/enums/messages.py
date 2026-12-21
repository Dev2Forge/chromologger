from enum import StrEnum


class MessagesEnum(StrEnum):
    WARN_ENV = ('If you install "chromologger[crypt]", PLEASE keep your ".env" with '
                'backup always, if you lost it, NEVER COULD RECOVERY YOUR ENCRYPTED '
                'LOGS. NEVER!!!')
    MSG_DOCS = 'Check https://docs.dev2forge.is-a.software/chromologger/ for docs'
    MSG_LOG_EXPT = 'Logging exception'
    MSG_LOG_INFO = 'Logging exception'
    MSG_LOG_ENCRYPT = 'Encrypting message'
    MSG_LOG_DECRYPT = 'Decrypting message'
    MSG_LOG_DECRYPT_F = 'Decrypting file'
    MSG_EXPT_FILE_READY = 'Check that the file is already to write'
    MSG_TRY_AGAIN = 'Try call again'
    MSG_OPEN_FILE = 'Opening log file'
    MSG_CLOSE_FILE = 'Closing log file'
    MSG_WARN_CRYPT_MISSING_PACKAGE_DOT = (
        'Please install "chromologger[crypt]" and check that "python-dotenv" package '
        'was installed to access to encrypt methods')
    MSG_WARN_CRYPT_MISSING_PACKAGE_CRYPT = (
        'Please install "chromologger[crypt]" and check that "cryptography" package '
        'was installed to access to encrypt methods')
    MSG_CRYPT_INSTALL = (
        "Please install 'chromologger[crypt]' to access to encryption capacity!")
    MSG_CRYPT_INVT = (
        "Fatal, you've lost the log on line #{line} because env "
        "variable IS NOT CORRECT for this log line!")
