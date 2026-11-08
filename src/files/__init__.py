from typing import Annotated

from pydantic import Discriminator

from src.files.aws.deploy_script import DeployScript
from src.files.aws.deployment_guide import DeploymentGuide
from src.files.aws.stack_yaml import StackYaml
from src.files.claude_md_file import ClaudeMdFile
from src.files.file import File
from src.files.github.code_owners_file import CodeOwnersFile
from src.files.github.workflows.claude_review_workflow import (
    ClaudeReviewWorkflow,
)
from src.files.github.workflows.lat_docs_workflow import LatDocsWorkflow
from src.files.github.workflows.pre_commit_run_workflow import (
    PreCommitRunWorkflow,
)
from src.files.github.workflows.tests_workflow import TestsWorkflow
from src.files.github.workflows.version_patch_workflow import (
    VersionPatchWorkflow,
)
from src.files.gitignore import Gitignore
from src.files.lat_md.index_md import LatIndexFile
from src.files.mit_license import MitLicense
from src.files.package_pyproject_toml import Dependency, PackagePyprojectToml
from src.files.pre_commit_config import PreCommitConfig
from src.files.py_typed_file import PyTypedFile
from src.files.python_version_file import PythonVersion, PythonVersionFile
from src.files.readme import ReadmeFile
from src.files.setup_script import SetupScript
from src.files.src.package_init_py import PackageFile
from src.files.static_site.index_html import IndexHtml

AnyFile = Annotated[
    File
    | PackageFile
    | MitLicense
    | Gitignore
    | PackagePyprojectToml
    | PreCommitConfig
    | ReadmeFile
    | TestsWorkflow
    | SetupScript
    | VersionPatchWorkflow
    | PreCommitRunWorkflow
    | PyTypedFile
    | CodeOwnersFile
    | PythonVersionFile
    | ClaudeReviewWorkflow
    | IndexHtml
    | StackYaml
    | DeployScript
    | DeploymentGuide
    | ClaudeMdFile
    | LatIndexFile
    | LatDocsWorkflow,
    Discriminator("type"),
]

__all__ = [
    "AnyFile",
    "ClaudeMdFile",
    "ClaudeReviewWorkflow",
    "CodeOwnersFile",
    "Dependency",
    "DeployScript",
    "DeploymentGuide",
    "File",
    "Gitignore",
    "IndexHtml",
    "LatDocsWorkflow",
    "LatIndexFile",
    "MitLicense",
    "PackageFile",
    "PackagePyprojectToml",
    "PreCommitConfig",
    "PreCommitRunWorkflow",
    "PyTypedFile",
    "PythonVersion",
    "PythonVersionFile",
    "ReadmeFile",
    "SetupScript",
    "StackYaml",
    "TestsWorkflow",
    "VersionPatchWorkflow",
]
