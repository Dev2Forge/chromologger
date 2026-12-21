# Change log

All relevant versions and changes of the project **Chromologger**.

---

## [0.3.0] - 2026-12-20

- Format source code with PEP specifications
- Fix some type support for python `3.8` and `3.9`
- Export `LogType` to acces from out module code
- Fix log 'decryption' with better messages than previous, now when decrypt fails log like this:

<pre><font color="#C01C28">[ERROR] Fatal, youve lost the log on line #0 because env variable IS NOT CORRECT for this log line!</font>
<font color="#C01C28">[ERROR] Fatal, youve lost the log on line #3 because env variable IS NOT CORRECT for this log line!</font>
<font color="#C01C28">[ERROR] Fatal, youve lost the log on line #19 because env variable IS NOT CORRECT for this log line!</font>
<font color="#C01C28">[ERROR] Fatal, youve lost the log on line #1008 because env variable IS NOT CORRECT for this log line!</font></pre>

## [0.2.0] - 2026-12-19

- Added support to encryption logs (encrypt and decrypt methods)
- Added different level logs (info, error, result, and others)

## [0.1.9] - 2025-07-16

### Added

- Added the 'FileManager' class, responsible for managing all file-related operations: opening, closing, writing and
  reading. It improves cohesion and complies with the **SOLID** principle of single responsibility.
- Support for relative paths when defining log files, solving them correctly with 'pathlib.Way`.

### Changed

- The 'log_file_name' parameter in the 'Logger' class is no longer required (unless you explicitly specify a path).
- The script that instantiated the logger is now automatically detected:
    1. The directory of the calling script is obtained.
    2. The path of the log file is constructed in that directory.
    3. If no name is given, the default value 'log is used.log'.
- Migration of the calculation of absolute routes of ' os.route 'to' pathlib.Way`.

> ️ ️ If the file name does not include explicit path, it is created in the same directory from where the logger was
> invoked.

---

## [0.1. 9rc2]

- Update of the README.md .

---

## [0.1. 9rc1]

- Final testing of the release candidate before release.

---

## [0.1. 9a2]

- Correction in the name of the log file that caused errors in some systems.

---

## [0.1. 9a1]

- Refactor of the route handling: from 'os` to 'pathlib'.
- Full support for relative paths.
- New log message format:
    - 'Log` method:
      "'txt
      [INFORMATION][2025-07-15 17:57:50.137718] - Registration message
      ```
    - 'log_e` method:
      "'txt
      [ERROR][2025-07-15 18:57:50.137718] - Exception-FileNotFoundError - Archive- ruta/al/archivo.py -Error line:
      35-Message: error description
      ```
- Improvements in the opening and writing of files.

---

## [0.1.8]

- Improved error handling in 'log_e (e: Exception)`.
- Updating the user name in the logs.

---

## [0.1.7]

- Correction of minor errors.

---

## [0.1.6]

- Updating of dependencies.

---

## [0.1.5]

- Fix: Added the missing import of 'traceback`.

---

## [0.1.4]

- Improvement in the automatic handling of dependencies using 'pip' directly instead of `threads'.

---

## [0.1.3]

- Automatic installation of dependencies; the user no longer has to install them manually.

---

## [0.1.2]

- Fixing of errors related to the publication in PyPI (twine).

---

## [0.1.1]

- Correction of several minor errors.

---

## [0.1.0]

- Initial version of the project.

---

For more details, visit:

- ... Documentación: https://docs .dev2forge.software / chromologger/
- Repos Repository: https://github.com/Dev2Forge/chromologger
- P PyPI: https://pypi.org/project/chromologger  
