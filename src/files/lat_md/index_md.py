from pathlib import Path
from typing import Literal

from src.files._base import FileBase
from src.files._types import FileType


class LatIndexFile(FileBase):
    type: Literal[FileType.LAT_INDEX] = FileType.LAT_INDEX
    relative_path: Path = Path("lat.md/index.md")
    content: str = """\
# Index

"""
