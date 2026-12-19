# CHROMOLOGGER

---

<div align="center" style="display: flex; align-items: center; justify-content: center; margin: 10px 0; gap: 10px; max-height: 48px; height: 48px;">
  <a href="https://github.com/sponsors/tutosrive" target="_blank">
  <img src="https://img.shields.io/badge/Sponsor-tutosrive-blue?style=for-the-badge&logo=github" alt="Sponsor me on GitHub">
</a>
  <a href="https://www.buymeacoffee.com/tutosrive">
    <img 
      src="https://img.buymeacoffee.com/button-api/?text=Buy me a coffee&emoji=☕&slug=tutosrive&button_colour=FFDD00&font_colour=000000&font_family=Cookie&outline_colour=000000&coffee_colour=ffffff" 
      style="height: 30px; width: auto; object-fit: contain; border-radius: 6px;" 
      alt="Buy me a coffee button">
  </a>
</div>

---

<!-- Badges -->
  <div>
<!-- Total downloads -->
    <a href="https://pepy.tech/projects/chromologger"><img src="https://static.pepy.tech/badge/chromologger" alt="PyPI Downloads"></a>
<!-- Versión actual -->
    <a href="https://pypi.org/project/chromologger/"><img alt="PyPI - Version" src="https://img.shields.io/pypi/v/chromologger?label=chromologger"></a>
<!-- Python versions supported -->
    <a href="https://python.org/"><img alt="PyPI - Python Version" src="https://img.shields.io/pypi/pyversions/chromologger"></a> 
<!-- Author -->
    <a href="https://github.com/tutosrive"><img alt="Static Badge" src="https://img.shields.io/badge/Tutos%20Rive-Author-brightgreen"></a>
<!-- Licencia -->
    <a href="https://raw.githubusercontent.com/tutosrive/chromologger/main/LICENSE"><img alt="GitHub License" src="https://img.shields.io/github/license/tutosrive/chromologger"></a>
  </div>

```shell
pip install chromologger
```

> To support log encription
> ```shell
> pip install chromologger[crypt]
> ```

---
Check This:

<a href="https://mintlify.wiki/Dev2Forge/chromologger"><img height="250" alt="image" src="https://github.com/user-attachments/assets/5444894c-35f0-4abe-a9bf-6f257825dfc9" /></a>
---

> Linux Commands - Android app, reference for +1900 commands, check in: <div align="center"><a href="https://play.google.com/store/apps/details?id=com.srm.whysudo.pro"><img src="https://cdn.jsdelivr.net/gh/tutosrive/images-projects-srm-trg@main/others/whysudo/v1/playstore-getin.svg" height="40" /></a></div>
>
> <div align="center">
> <img src="https://cdn.jsdelivr.net/gh/tutosrive/images-projects-srm-trg@main/others/whysudo/v1/mc-main.webp" height="200"/>
> <img src="https://cdn.jsdelivr.net/gh/tutosrive/images-projects-srm-trg@main/others/whysudo/v1/mc-search.webp" height="200"/>
> <img src="https://cdn.jsdelivr.net/gh/tutosrive/images-projects-srm-trg@main/others/whysudo/v1/mc-allcommands.webp" height="200"/>
</div>

"**Chromologger**" is an micro-module to write your logs structured in a single line, allow to you save simple logs (`info`, `error`, `result`, e.t.c.) and now in release `>=0.2.0` you can encrypt every single line of your log file and save the encryption key in your `.env` file.

## Main features

- **Automatic logging** - Every single one log have this format `[{LOG_TYPE}][{time.now}] {msg}`
- **Exception manage** - Complete Traceback with file, line and description error 
- **Log files ordered** - Support various levels of log, like `info`, `error`, `result`, e.t.c.
- **Automatic path manage** - Detect the file which call the log function (to get traceback)
- **Simple API** - Simple to use in any project with minium dependencies (just [`python-dotenv`](https://pypi.org/project/python-dotenv/) and [cryptography](https://pypi.org/project/cryptography/) in `[crypt]` install)

### Log format example

**Descriptive message:**
```shell
[INFO][2025-01-06 19:52:08.636560] - App started successfully
```

**Exception log:**
```shell
[ERROR][2025-01-06 19:52:08.636560] - Exception: FileNotFoundError - File: c:\Users\app\main.py - ErrorLine: 35 - Message: [Errno 2] No such file or directory: './data/config.json'
```

**Encrypted log:**
```plain
gAAAAABrJsDd7EWAUDcvv0XmGk0PZxZH48Xp4fq84slNp7NVKUh6OUxtA5O9_CKqRePaTSjYrLJwlOzmfjlgrjDoAPz4WkVCjKXZbC9dgFYYA7ZF0NpH4taC4y0m0NzFBzh_XpNCEIAV9VubeedIOXoocUu8GuZCXc3FHYfoF4w1ESZPYlgwtVCed-m5G9rficT0yazBwW-Pqp9fXnSIisnufRVoVsQyhA==
```

And how looks decrypted, what message said?: `[INFO][2026-12-19 12:37:33.678357] - App Started, my password is 123@ksdisdjsdl--=934834**7^*%$#`

**YEAH, now you can save your logs so secure, with encription**

## API Quick Docs

#### Constructor instance
```py
Logger.__init__(log_file_name: str = 'log.log', env_file: str = '.env.example', encoding: str = 'utf-8', is_debug: bool = True)
```

- **log_file_name** (str, opcional): Path where you save your logs (relative or absolute path)
- **env_file**: Just used if you use `encrypted` methods, is the path of your `.env` file (to save encryption password)
- **encoding**: Just used if you use `encrypted` methods, is the `.env` encoding
- **is_debug**: To enable/disable `chromologger` module internal logs

### log(msg: any) → None
Log with `INFO` level

### log_e(e: Exception) → None
Log with `exception` level

### log_encrypt(msg: Any, log_type: log_types = 'info', **kwargs) → None
Log with `{log_type}` level, encrypt your `msg` and save the encription password to

### close() → bool
Close the log file

## Formats

### Timestamp
- **Format**: `YYYY-MM-DD HH:MM:SS.microseconds`

### Log levels
- **info**: General log
- **error**: Exception logs
- **warn**: Warning messages
- **success**: Operation completed log
- **result**: Result from an operation
- **test**: Use as you want

### File paths manage
- **Automatic detection**: Identify the script calle path
- **Relative paths**: Complete support for `./logs/app.log`
- **Absolute paths**: Absolute paths from your system

### Folder should to exists

**If you get an `FileNotFoundError`**
```python
# Error: Dir don't exist
logger = Logger('./logs_inexistent/app.log')

# Make before the directory
import os
os.makedirs('./logs', exist_ok=True)
logger = Logger('./logs/app.log')
```

## Future feature ._.

- Context managers (with statement)
- Custom log format

## Folder resources

- **[Complete Docs](https://docs.dev2forge.software/chromologger/)** - Advanced docs examples and explanations
- **[PyPI Package](https://pypi.org/project/chromologger/)** - Package and vesions information
- **[GitHub Repository](https://github.com/Dev2Forge/chromologger)** - Source code
- **[Changelog](https://github.com/Dev2Forge/chromologger/blob/main/CHANGELOG.md)** - History of changes across versions

## Contributions
¡Contributions are welcome!:

1. Create an [Issue](https://github.com/Dev2Forge/chromologger/issues) if you find bugs
2. Make a [Pull Request](https://github.com/Dev2Forge/chromologger/pulls) with features or improvements
3. Share feedback in [Discussions](https://github.com/Dev2Forge/chromologger/discussions)

## Licence

Under MIT licence. Check [LICENSE](https://raw.githubusercontent.com/tutosrive/chromologger/main/LICENSE).

---

Developed by [tutosrive](https://github.com/tutosrive) with ❤️ for Python community. (check [Why Sudo?](https://play.google.com/store/apps/details?id=com.srm.whysudo.pro))