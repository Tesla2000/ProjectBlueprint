from __future__ import annotations

from abc import ABC
from collections.abc import Mapping
from contextlib import ExitStack
from pathlib import Path

from pydantic import BaseModel, Field

from src.files import (
    ClaudeLocalSettingsFile,
    ClaudeMdFile,
    ClaudeReviewWorkflow,
    ClaudeSettingsFile,
    CodeOwnersFile,
    Gitignore,
    MitLicense,
    ReadmeFile,
)
from src.files._base import FileBase
from src.templates._type import TemplateType


def read_description(
    data: Mapping[str, object],  # ignore
) -> str:
    description = data["description"]
    if not isinstance(description, str):
        msg = f"{description=} is not an instance of str"
        raise TypeError(msg)
    return description


def _default_readme(
    data: Mapping[str, object],  # ignore
) -> ReadmeFile:
    return ReadmeFile(description=read_description(data))


class Template(BaseModel, ABC):
    type: TemplateType
    description: str
    author: str = "Tesla2000"
    repo_name: str
    license: MitLicense | None = MitLicense()
    readme: ReadmeFile | None = Field(default_factory=_default_readme)
    code_owners_file: CodeOwnersFile | None = CodeOwnersFile()
    gitignore: Gitignore | None = Gitignore()
    claude_review_workflow: ClaudeReviewWorkflow | None = (
        ClaudeReviewWorkflow()
    )
    claude_md: ClaudeMdFile | None = ClaudeMdFile()
    claude_settings: ClaudeSettingsFile | None = ClaudeSettingsFile()
    claude_local_settings: ClaudeLocalSettingsFile | None = (
        ClaudeLocalSettingsFile()
    )

    @property
    def files(self) -> tuple[FileBase, ...]:
        return tuple(
            filter(
                None,
                (
                    self.readme,
                    self.code_owners_file,
                    self.gitignore,
                    self.license,
                    self.claude_review_workflow,
                    self.claude_md,
                    self.claude_settings,
                    self.claude_local_settings,
                ),
            )
        )

    def generate(self, project_root: Path) -> None:
        with ExitStack() as stack:
            for file in self.files:
                stack.enter_context(file.revert_on_fail(project_root))
                file.write(project_root)
