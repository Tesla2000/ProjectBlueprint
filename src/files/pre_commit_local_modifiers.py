from pathlib import Path
from typing import Literal

from src.files._base import FileBase
from src.files._types import FileType


class PreCommitLocalModifiers(FileBase):
    type: Literal[FileType.PRE_COMMIT_LOCAL_MODIFIERS] = (
        FileType.PRE_COMMIT_LOCAL_MODIFIERS
    )
    relative_path: Path = Path(".pre-commit/local-modifiers.json")
    content: str = "[]\n"
