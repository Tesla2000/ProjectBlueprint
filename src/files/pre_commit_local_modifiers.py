import json
from pathlib import Path
from typing import Literal

from pydantic_settings import CliImplicitFlag

from src.files._base import FileBase
from src.files._types import FileType


class PreCommitLocalModifiers(FileBase):
    type: Literal[FileType.PRE_COMMIT_LOCAL_MODIFIERS] = (
        FileType.PRE_COMMIT_LOCAL_MODIFIERS
    )
    relative_path: Path = Path(".pre-commit/local-modifiers.json")
    generate_stubs: CliImplicitFlag[bool] = False
    content: str = "[]\n"

    def _get_content(self, project_root: Path) -> str:
        if not self.generate_stubs:
            return self.content
        hooks: list[dict[str, object]] = [
            {"type": "generate-stubs", "directories": [project_root.name]}
        ]
        return json.dumps(hooks, indent=2) + "\n"
