from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path

from pydantic import BaseModel, ConfigDict


class _FileSnapshot(BaseModel):
    model_config = ConfigDict(frozen=True)

    path: Path
    content: str | None

    @contextmanager
    def revert_on_fail(
        self,
    ) -> Generator[None, None, None]:
        try:
            yield
        except Exception:
            self._restore()
            raise

    def _restore(self) -> None:
        if self.content is None:
            self.path.unlink()
        else:
            self.path.write_text(self.content, encoding="utf-8")


class FileBase(BaseModel):
    model_config = ConfigDict(frozen=True)

    relative_path: Path
    content: str

    def write(self, project_root: Path) -> None:
        path = self._get_path(project_root)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self._get_content(project_root))

    @contextmanager
    def revert_on_fail(
        self, project_root: Path
    ) -> Generator[None, None, None]:
        with self._snapshot(project_root).revert_on_fail():
            yield

    def _snapshot(self, project_root: Path) -> _FileSnapshot:
        path = self._get_path(project_root)
        content = path.read_text(encoding="utf-8") if path.exists() else None
        return _FileSnapshot(path=path, content=content)

    def _get_path(self, project_root: Path) -> Path:
        return project_root.joinpath(self.relative_path)

    def _get_content(self, _: Path) -> str:
        return self.content
