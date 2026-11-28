from __future__ import annotations

import shutil
from collections.abc import Generator, MutableMapping
from contextlib import contextmanager
from os import PathLike
from pathlib import Path
from typing import Annotated

from pydantic import AfterValidator, Field, model_validator
from pydantic.alias_generators import to_snake
from pydantic_settings import (
    BaseSettings,
    CliApp,
    CliPositionalArg,
    SettingsConfigDict,
)

from src.setup import GitHubSetup
from src.templates import AnyTemplate


def _ensure_absolute(path: Path) -> Path:
    if not path.is_absolute():
        msg = f"{path} is not absolute"
        raise ValueError(msg)
    return path


class Generate(BaseSettings):
    model_config = SettingsConfigDict(
        cli_kebab_case=True,
        cli_parse_args=True,
        env_nested_delimiter="__",
    )

    project_path: CliPositionalArg[
        Annotated[Path, AfterValidator(_ensure_absolute)]
    ]
    template: AnyTemplate
    setup: GitHubSetup = Field(default_factory=GitHubSetup)

    @model_validator(mode="before")
    @staticmethod
    def _assign_repo_name(
        data: MutableMapping[str, object],  # ignore
    ) -> MutableMapping[str, object]:  # ignore
        template = data.setdefault("template", {})
        if not isinstance(template, MutableMapping):
            return data
        project_path = data.get("project_path")
        if not isinstance(project_path, (str, PathLike)):
            return data
        template["repo_name"] = data.get(
            "repo_name", to_snake(Path(project_path).name).replace("_", "-")
        )
        return data

    def cli_cmd(self) -> None:
        self.project_path.mkdir()
        with self._remove_project_on_fail():
            self.template.generate(self.project_path)
            self.setup.run(self.project_path)

    @contextmanager
    def _remove_project_on_fail(
        self,
    ) -> Generator[None]:
        try:
            yield
        except Exception:
            shutil.rmtree(self.project_path)
            raise


if __name__ == "__main__":
    CliApp.run(Generate)
