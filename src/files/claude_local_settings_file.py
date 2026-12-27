import json
from collections.abc import Mapping
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

from src.files._base import FileBase
from src.files._types import FileType


class ClaudeLocalSettingsFile(FileBase, BaseSettings):
    """Writes .claude/settings.local.json with secrets exposed as env vars.

    The file is created with 0600 permissions because it holds secret values.
    Values can be passed directly or read from CLAUDE_LOCAL_SETTINGS_* env vars.
    """

    model_config = SettingsConfigDict(
        frozen=True,
        env_prefix="CLAUDE_LOCAL_SETTINGS_",
    )

    type: Literal[FileType.CLAUDE_LOCAL_SETTINGS] = (
        FileType.CLAUDE_LOCAL_SETTINGS
    )
    relative_path: Path = Path(".claude/settings.local.json")
    content: str = ""
    env: Mapping[str, SecretStr] = Field(default_factory=dict)

    def write(self, project_root: Path) -> None:
        super().write(project_root)
        self._get_path(project_root).chmod(0o600)

    def _get_content(self, _: Path) -> str:
        env = {
            name: secret.get_secret_value()
            for name, secret in self.env.items()
        }
        return json.dumps({"env": env}, indent=2) + "\n"
