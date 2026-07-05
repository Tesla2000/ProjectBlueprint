from pathlib import Path
from typing import Literal

from src.files._base import FileBase
from src.files._types import FileType


class ClaudeSettingsLocal(FileBase):
    type: Literal[FileType.CLAUDE_SETTINGS_LOCAL] = (
        FileType.CLAUDE_SETTINGS_LOCAL
    )
    relative_path: Path = Path(".claude/settings.local.json")
    content: str = """\
{
  "permissions": {
    "deny": [
      "Bash(git commit *)",
      "Bash(git commit)"
    ]
  }
}
"""
