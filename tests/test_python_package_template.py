from pathlib import Path

from src.files import PreCommitConfig, PreCommitLocalModifiers
from src.templates import PythonPackage


class TestPythonPackageTemplate:
    @staticmethod
    def test_generates_local_modifiers_file() -> None:
        template = PythonPackage(repo_name="demo-pkg", description="Demo")
        assert any(
            isinstance(file, PreCommitLocalModifiers)
            for file in template.files
        )

    @staticmethod
    def test_generates_pre_commit_config_with_shared_modifiers() -> None:
        template = PythonPackage(repo_name="demo-pkg", description="Demo")
        configs = [
            file
            for file in template.files
            if isinstance(file, PreCommitConfig)
        ]
        assert len(configs) == 1
        assert configs[0].relative_path == Path(".pre-commit-config.yaml")
