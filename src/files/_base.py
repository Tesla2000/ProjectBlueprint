from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path
from typing import Annotated

from pydantic import BaseModel, ConfigDict


class FileBase(BaseModel):
    model_config = ConfigDict(frozen=True)

    relative_path: Path
    content: str

    def write(self, project_root: Path) -> None:
        path = self.get_path(project_root)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self._get_content(project_root))

    def get_path(self, project_root: Path) -> Path:
        return project_root.joinpath(self.relative_path)

    def _get_content(self, _: Path) -> str:
        return self.content

    @contextmanager
    def revert_on_fail(
        self, project_root: Path
    ) -> Annotated[Generator[None, None, None], Exception]:
        content = None
        path = self.get_path(project_root)
        if path.exists():
            content = path.read_text()
        try:
            yield
        except Exception:
            if content is None:
                path.unlink()
            else:
                path.write_text(content)
            raise
