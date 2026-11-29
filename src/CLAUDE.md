# CLAUDE.md (src)

## What this project does

`projectblueprint` is a generator. It scaffolds a new Python project on disk (or a
static site) and sets up its GitHub repository. It does not ship a library itself.

Running it creates `project_path` with a set of files from the chosen template, then runs
the GitHub setup. Run `uv run python -m src --help` to see the flags. `project_path` is a
positional argument and must be absolute.

The entry point is `src/__main__.py`. It defines `Generate(BaseSettings)`, which is run
through `CliApp.run`. `cli_cmd` does three things:

1. Creates `project_path` (it must be absolute).
2. Calls `template.generate(project_path)`, which writes every file the template lists.
3. Calls `setup.run(project_path)`, which runs `src/setup/setup.sh` (git init, submodules,
   pre-commit install) and optionally creates the GitHub repo and branch protection.

If any step fails, the project directory is removed again.

## Layout

| Path | Role |
|---|---|
| `__main__.py` | CLI entry point (`Generate`) |
| `templates/` | Project types: `PythonPackage`, `CliPackage`, `StaticSite`. `AnyTemplate` is the discriminated union over `type`. `_base.py` holds `Template` (common files), `_python.py` holds `PythonTemplate` (Python-only files). |
| `files/` | One class per generated file (`FileBase` subclass with a default `relative_path` and `content`). Subfolders group them: `github/`, `github/workflows/`, `aws/`, `static_site/`, `src/`. |
| `files/_types.py`, `templates/_type.py` | `FileType` and `TemplateType` enums. Each class sets `type` to its enum value; this is the discriminator. |
| `setup/` | GitHub and local git setup: `GitHubSetup`, `RepoSettings`, `BranchProtectionSettings`, `setup.sh`. |
| `../tests/` | Test package for the generator. |

Each template is a pydantic model with optional fields for each file. A `None` field means
the file is not generated. `Template.files` and `PythonTemplate.files` collect the non-`None`
fields in the order they are written.

## Conventions

These follow the rules in the repo-root `CLAUDE.md` and `.claude/rules/`:

- Classes only. The existing module-level `_default_*` helpers (used for
  `Field(default_factory=...)`) predate this rule. Do not add new free functions; put new
  logic in a class method or a model validator.
- Pydantic `BaseModel` for all classes that are not Protocols. Use `InstanceOf[...]` for
  third-party non-pydantic types.
- Use `NamedTuple` for fixed-shape return values, not plain tuples.
- Type hint all arguments and return values. Never use `Any`.
- Imports come from package `__init__.py` files (`src.files`, `src.templates`), not from
  private submodules.
- Tests use pytest only. Run `uv run pre-commit run --files <changed files>` before finishing.

## How to add a modification

### Add a new generated file

1. Create `src/files/<name>.py`:

   ```python
   from pathlib import Path
   from typing import Literal

   from src.files._base import FileBase
   from src.files._types import FileType


   class MyFile(FileBase):
       type: Literal[FileType.MY_FILE] = FileType.MY_FILE   # only if the file needs a type tag
       relative_path: Path = Path("path/in/new/project.txt")
       content: str = "..."
   ```

   Add `MY_FILE` to `FileType` in `src/files/_types.py` if you used a type tag.
2. Export it from `src/files/__init__.py` (import and add to `__all__`).
3. Add the field to the template that should write it, and include it in that template's
   `files` property. For all templates, edit `Template` in `src/templates/_base.py`. For
   Python projects only, edit `PythonTemplate` in `src/templates/_python.py`. For one
   template, edit that template's own class (for example `src/templates/package.py`).
4. Set the default in the field (`MyFile()`) so every project gets it, or `None` to opt out.
5. Add a test in `tests/` that generates the template and checks the file exists with the
   expected content.

### Change the content of an existing file

Edit the `content` default in that file's class (for example `ClaudeMdFile` in
`src/files/claude_md_file.py`, or `_MAIN_PY_CONTENT` in `src/templates/cli_package.py`).
Templates that build content from data use the `_default_*` factory functions to read
values such as `description`, `python_version`, and `repo_name`.

### Add a new project template

1. Add a value to `TemplateType` in `src/templates/_type.py`.
2. Create `src/templates/<name>.py` with a class that subclasses `Template` (or
   `PythonTemplate` for Python projects). Set `type: Literal[TemplateType.X] = TemplateType.X`.
   Override `files` the same way `PythonPackage` does.
3. Add the class to the `AnyTemplate` union in `src/templates/_any_template.py`, and export
   it from `src/templates/__init__.py`. The `Discriminator("type")` needs the new `Literal`.

### Add a GitHub setup step

Extend `GitHubSetup` in `src/setup/github.py`, or add a settings model in `src/setup/`.
Shell steps that run on the new project go in `src/setup/setup.sh`, which runs inside the
generated project folder after its files are written.

## Checks before finishing a change

- `uv run pre-commit run --files <each changed file>` passes.
- New or changed behavior has tests in `tests/`.
- The generated output still matches the template you changed: generate a throwaway project
  into the scratchpad directory and inspect it, without running the GitHub step (no
  `github_token`).
