from __future__ import annotations

from abc import ABC
from collections.abc import Mapping
from pathlib import Path
from typing import Self

from pydantic import Field, model_validator

from src.files import (
    Dependency,
    File,
    PackageFile,
    PreCommitConfig,
    PreCommitLocalModifiers,
    PreCommitRunWorkflow,
    PythonVersion,
    PythonVersionFile,
    SetupScript,
    TestsWorkflow,
)
from src.files._base import FileBase
from src.templates._base import Template


def _default_python_version_file(
    data: Mapping[str, object],  # ignore
) -> PythonVersionFile:
    python_version = data["python_version"]
    if not isinstance(python_version, PythonVersion):
        msg = (
            f"{python_version=} is not an instance of {PythonVersion.__name__}"
        )
        raise TypeError(msg)
    return PythonVersionFile(python_version=python_version)


def _default_pre_commit_config(
    data: Mapping[str, object],  # ignore
) -> PreCommitConfig:
    python_version = data["python_version"]
    if not isinstance(python_version, PythonVersion):
        msg = (
            f"{python_version=} is not an instance of {PythonVersion.__name__}"
        )
        raise TypeError(msg)
    return PreCommitConfig(
        python_version=python_version,
        mypy_additional_dependencies=(
            Dependency(name="pydantic", constraint=">=2.8.2"),
        ),
    )


class PythonTemplate(Template, ABC):
    python_version: PythonVersion = PythonVersion(minor=12)
    pre_commit_run_workflow: PreCommitRunWorkflow | None = (
        PreCommitRunWorkflow()
    )
    tests_workflow: TestsWorkflow | None = TestsWorkflow()
    pre_commit_config: PreCommitConfig | None = Field(
        default_factory=_default_pre_commit_config
    )
    pre_commit_local_modifiers: PreCommitLocalModifiers = (
        PreCommitLocalModifiers()
    )
    setup_script: SetupScript | None = SetupScript()
    python_version_file: PythonVersionFile | None = Field(
        default_factory=_default_python_version_file
    )
    package_file: PackageFile | None = PackageFile()
    tests_init_file: File | None = File(
        relative_path=Path("tests/__init__.py"), content=""
    )

    @model_validator(mode="after")
    def _propagate_python_version(self) -> Self:
        if self.readme is None:
            return self
        self.readme = self.readme.model_copy(
            update={"python_version": self.python_version}
        )
        return self

    @property
    def files(self) -> tuple[FileBase, ...]:
        return (
            *super().files,
            *filter(
                None,
                (
                    self.pre_commit_run_workflow,
                    self.tests_workflow,
                    self.pre_commit_config,
                    self.pre_commit_local_modifiers,
                    self.setup_script,
                    self.python_version_file,
                    self.package_file,
                    self.tests_init_file,
                ),
            ),
        )
