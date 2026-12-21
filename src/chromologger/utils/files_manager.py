from __future__ import annotations

from pathlib import Path
from typing import IO, Literal, Union

from chromologger.enums.others import FilesMetadata

open_write_modes = Literal[
    "w+",
    "+w",
    "wt+",
    "w+t",
    "+wt",
    "tw+",
    "t+w",
    "+tw",
    "a+",
    "+a",
    "at+",
    "a+t",
    "+at",
    "ta+",
    "t+a",
    "+ta",
    "w",
    "wt",
    "tw",
    "a",
    "at",
    "ta",
]
open_modes = Literal[
    "r+",
    "+r",
    "rt+",
    "r+t",
    "+rt",
    "tr+",
    "t+r",
    "+tr",
    "x+",
    "+x",
    "xt+",
    "x+t",
    "+xt",
    "tx+",
    "t+x",
    "+tx",
    "x",
    "xt",
    "tx",
    "r",
    "rt",
    "tr",
    "U",
    "rU",
    "Ur",
    "rtU",
    "rUt",
    "Urt",
    "trU",
    "tUr",
    "Utr",
    open_write_modes,
]


class FileManager:
    @staticmethod
    def open_file(
            file_relative_path: str,
            mode: open_modes = "a",
            encoding: str = FilesMetadata.DFT_ENCODING,
    ) -> Union[IO, None]:
        __file_path = FileManager.get_abs_path(file_relative_path)
        __file_opened: Union[IO, None] = None
        __file_opened = Path(__file_path).open(mode=mode, encoding=encoding)
        return __file_opened

    @staticmethod
    def write_plain_text_file(
            file_path: str, message: str, mode: open_write_modes = "a"
    ) -> None:
        __file_opened: Union[IO, None] = FileManager.open_file(file_path, mode=mode)
        if __file_opened is not None:
            __file_opened.write(str(message))
            __file_opened.close()
        else:
            raise FileNotFoundError(f"File referenced don't exists: {file_path}")

    @staticmethod
    def write_plain_text_lines(
            file_path: str, lines: list[str], mode: open_modes = "a"
    ) -> None:
        __file_opened: Union[IO, None] = FileManager.open_file(file_path, mode=mode)
        if __file_opened is not None:
            __file_opened.writelines(lines)
            __file_opened.close()
        else:
            raise FileNotFoundError(f"File referenced don't exists: {file_path}")

    @staticmethod
    def get_abs_path(relative_path: str) -> str:
        return str(Path(relative_path).resolve().absolute())

    @staticmethod
    def get_abs_dir(relative_path: str) -> str:
        return str(Path(relative_path).resolve().absolute().parent)

    @staticmethod
    def join_paths(base_path: str, *others_paths: str) -> str:
        return str(
            Path(base_path)
            .resolve()
            .absolute()
            .joinpath(*others_paths)
            .resolve()
            .absolute()
        )
