# v0.3.0dev1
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
    - v0.3.0dev1: Check [this](https://github.com/tutosrive/chromologger/blob/master/CHANGELOG.md#030---2026-12-20) for docs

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
@version 0.3.0dev1
@since 2024
"""
from .enums.others import LogType
from .main import Logger, __author__, __version__

__all__ = ["LogType", "Logger", "__author__", "__version__"]
