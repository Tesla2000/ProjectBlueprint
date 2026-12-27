from __future__ import annotations

from pathlib import Path
from typing import Literal

from src.files._base import FileBase
from src.files._types import FileType
from src.files.package_pyproject_toml import Dependency
from src.files.python_version_file import PythonVersion


class PreCommitConfig(FileBase):
    type: Literal[FileType.PRE_COMMIT_CONFIG] = FileType.PRE_COMMIT_CONFIG
    relative_path: Path = Path(".pre-commit-config.yaml")
    mypy_additional_dependencies: tuple[Dependency, ...] = ()
    python_version: PythonVersion
    content: str = """\
repos:
  - repo: https://github.com/PyCQA/autoflake
    rev: v2.3.3
    hooks:
      - id: autoflake
        args: [ --remove-all-unused-imports, --in-place ]
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.16.0
    hooks:
      - id: ruff-format
      - id: ruff
        args: [ "--extend-ignore=E501", --fix ]
  - repo: https://github.com/asottile/pyupgrade
    rev: v3.21.2
    hooks:
      - id: pyupgrade
        args: [ --$python-target-version-plus ]
  - repo: https://github.com/Yelp/detect-secrets
    rev: v1.5.0
    hooks:
      - id: detect-secrets
        args: [--exclude-files, '^(README\\.md|alembic/.*)$']
  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v2.3.0
    hooks:
      - id: mypy
        # mypy_additional_dependencies
        args: [ --strict, --config-file, pyproject.toml ]
        exclude: ^(tests/|scripts/|\\.claude/)
  - repo: https://github.com/Tesla2000/any-hook
    rev: v3.32.0
    hooks:
      - id: any-hook
        args: [--modifiers, .pre-commit/shared/modifiers.json, --modifiers, .pre-commit/local-modifiers.json]
"""

    def _get_content(self, project_root: Path) -> str:
        content = self.content.replace("$project-root", project_root.name)
        content = content.replace(
            "$python-target-version",
            f"py{self.python_version.major}{self.python_version.minor}",
        )
        return content.replace(
            "        # mypy_additional_dependencies\n",
            self._mypy_additional_dependencies_block(),
        )

    def _mypy_additional_dependencies_block(self) -> str:
        if not self.mypy_additional_dependencies:
            return ""
        return "        additional_dependencies:\n" + "".join(
            f"          - {dep}\n" for dep in self.mypy_additional_dependencies
        )
