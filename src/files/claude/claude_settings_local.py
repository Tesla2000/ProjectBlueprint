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
  },
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "EnterPlanMode",
        "hooks": [
          {
            "type": "command",
            "command": "echo '{\\"hookSpecificOutput\\":{\\"hookEventName\\":\\"PostToolUse\\",\\"additionalContext\\":\\"Interview me to find the goal for this change and the acceptance criteria. The baseline acceptance criteria is pre-commit and github test workflows passing.\\"}}'"
          }
        ]
      }
    ]
  }
}
"""
