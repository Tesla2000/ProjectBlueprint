from pathlib import Path
from typing import Literal

from src.files._base import FileBase
from src.files._types import FileType

_DEFAULT_IGNORED: tuple[str, ...] = (
    "/sandbox.py",
    "/.idea",
    "/.env",
    "/.venv",
    "/.vscode",
    "/.run/",
    "*__pycache__",
    "/docs/build/",
    "/.coverage",
    "/coverage.xml",
    "/junit.xml",
    "/.coverage",
    "__pycache__/",
    "*.pyc",
    "/.claude/settings.local.json",
)


class Gitignore(FileBase):
    type: Literal[FileType.GITIGNORE] = FileType.GITIGNORE
    relative_path: Path = Path(".gitignore")
    ignored: tuple[str, ...] = _DEFAULT_IGNORED
    content: str = "\n".join(_DEFAULT_IGNORED)
