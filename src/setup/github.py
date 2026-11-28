# Copyright (c) 2025 Filip Ratajczak
from __future__ import annotations

import os
import subprocess  # noqa: S404  # nosec B404
from collections.abc import Mapping
from pathlib import Path
from typing import Annotated, ClassVar

from github import Github
from github.AuthenticatedUser import AuthenticatedUser
from github.Repository import Repository
from pydantic import BaseModel, Field, SecretStr
from pydantic.alias_generators import to_snake

from src.setup.branch_protection_settings import BranchProtectionSettings
from src.setup.repo_settings import RepoSettings


class GitHubSetup(BaseModel):
    agent_auth_env_var: ClassVar[str] = "GH_TOKEN"

    github_token: SecretStr | None = None
    agent_github_token: SecretStr | None = None
    repo_name: str | None = None
    main_branch: str = "main"
    repo_settings: RepoSettings = RepoSettings()
    branch_protection_settings: BranchProtectionSettings | None = None
    repo_secrets: Mapping[str, SecretStr] = Field(default_factory=dict)

    def run(
        self, project_path: Path
    ) -> Annotated[None, TypeError, Exception, RuntimeError]:
        self._run_setup_script(project_path)
        self._write_agent_token(project_path)
        if self.github_token is not None:
            self._create_repo(project_path, self.github_token)

    @staticmethod
    def _run_setup_script(
        project_path: Path,
    ) -> Annotated[None, subprocess.CalledProcessError]:
        env = os.environ.copy()
        env["PATH"] = ":".join(
            [
                str(Path.home() / ".local" / "bin"),
                str(Path.home() / ".cargo" / "bin"),
                env.get("PATH", ""),
            ]
        )
        env.pop("VIRTUAL_ENV", None)
        env.pop("UV_PROJECT_ENVIRONMENT", None)
        subprocess.run(  # nosec B603 B607
            ["bash", str(Path("src/setup/setup.sh").resolve())],
            cwd=project_path,
            env=env,
            check=True,
        )

    def _write_agent_token(self, project_path: Path) -> None:
        if self.agent_github_token is None:
            return
        env_file = project_path / ".env"
        env_file.write_text(
            f"{self.agent_auth_env_var}="
            f"{self.agent_github_token.get_secret_value()}\n"
        )
        env_file.chmod(0o600)

    def _create_repo(
        self, project_path: Path, github_token: SecretStr
    ) -> Annotated[None, TypeError, Exception, RuntimeError]:
        repo_name = self.repo_name or to_snake(project_path.name).replace(
            "_", "-"
        )
        user = self._get_user(github_token)
        repo = user.create_repo(repo_name, **self.repo_settings.model_dump())
        self._populate_repo(project_path, repo)

    def _populate_repo(
        self, project_path: Path, repo: Repository
    ) -> Annotated[None, Exception, RuntimeError]:
        try:
            self._push_and_configure(project_path, repo)
        except Exception:
            repo.delete()
            raise

    @staticmethod
    def _get_user(
        github_token: SecretStr,
    ) -> Annotated[AuthenticatedUser, TypeError]:
        user = Github(github_token.get_secret_value()).get_user()
        if not isinstance(user, AuthenticatedUser):
            msg = f"{user=} is not an instance of {AuthenticatedUser.__name__}"
            raise TypeError(msg)
        return user

    def _push_and_configure(
        self, project_path: Path, repo: Repository
    ) -> Annotated[None, RuntimeError, subprocess.CalledProcessError]:
        subprocess.run(  # nosec B603 B607
            ["git", "remote", "add", "origin", repo.ssh_url],
            cwd=project_path,
            check=True,
        )
        push_result = subprocess.run(  # nosec B603 B607
            ["git", "push", "--no-verify", "-u", "origin", self.main_branch],
            cwd=project_path,
            capture_output=True,
            text=True,
            check=False,
        )
        if push_result.returncode:
            raise RuntimeError(push_result.stdout + push_result.stderr)
        self._configure_repo(repo)

    def _configure_repo(self, repo: Repository) -> None:
        if self.branch_protection_settings is not None:
            repo.get_branch(self.main_branch).edit_protection(
                **self.branch_protection_settings.model_dump(mode="json")
            )
        for name, secret in self.repo_secrets.items():
            repo.create_secret(name, secret.get_secret_value())
