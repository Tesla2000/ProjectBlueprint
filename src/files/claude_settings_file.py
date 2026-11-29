from pathlib import Path
from typing import Literal

from src.files._base import FileBase
from src.files._types import FileType


class ClaudeSettingsFile(FileBase):
    type: Literal[FileType.CLAUDE_SETTINGS] = FileType.CLAUDE_SETTINGS
    relative_path: Path = Path(".claude/settings.json")
    content: str = """\
{
  "extraKnownMarketplaces": {
    "agentic-hooks": {
      "source": {"source": "directory", "path": "./.claude/shared/hooks"}
    },
    "agentic-skills": {
      "source": {"source": "directory", "path": "./.claude/shared/skills"}
    },
    "agentic-agents": {
      "source": {"source": "directory", "path": "./.claude/shared/agents"}
    },
    "agentic-commands": {
      "source": {"source": "directory", "path": "./.claude/shared/commands"}
    }
  },
  "enabledPlugins": {
    "agentic-hooks@agentic-hooks": true,
    "agentic-skills@agentic-skills": true,
    "agentic-agents@agentic-agents": true,
    "agentic-commands@agentic-commands": true
  },
  "autoCompactWindow": 400000
}
"""
