import json
from pathlib import Path

from src.files import PreCommitConfig, PreCommitLocalModifiers, PythonVersion


class TestPreCommitConfig:
    @staticmethod
    def test_any_hook_reads_shared_and_local_modifier_files(
        tmp_path: Path,
    ) -> None:
        PreCommitConfig(python_version=PythonVersion(minor=12)).write(tmp_path)
        content = (tmp_path / ".pre-commit-config.yaml").read_text()
        assert (
            "args: [--modifiers, .pre-commit/shared/modifiers.json, "
            "--modifiers, .pre-commit/local-modifiers.json]"
        ) in content

    @staticmethod
    def test_inline_modifier_list_is_removed(tmp_path: Path) -> None:
        PreCommitConfig(python_version=PythonVersion(minor=12)).write(tmp_path)
        content = (tmp_path / ".pre-commit-config.yaml").read_text()
        assert '{"type": "remove-f-prefix"}' not in content


class TestPreCommitLocalModifiers:
    @staticmethod
    def test_empty_list_by_default(tmp_path: Path) -> None:
        PreCommitLocalModifiers().write(tmp_path)
        assert (
            json.loads(
                (tmp_path / ".pre-commit" / "local-modifiers.json").read_text()
            )
            == []
        )

    @staticmethod
    def test_generate_stubs_adds_hook_for_package_directory(
        tmp_path: Path,
    ) -> None:
        project = tmp_path / "my_package"
        PreCommitLocalModifiers(generate_stubs=True).write(project)
        assert json.loads(
            (project / ".pre-commit" / "local-modifiers.json").read_text()
        ) == [{"type": "generate-stubs", "directories": ["my_package"]}]
