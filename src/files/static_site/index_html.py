from __future__ import annotations

from pathlib import Path
from typing import Literal

from src.files._base import FileBase
from src.files._types import FileType


class IndexHtml(FileBase):
    type: Literal[FileType.INDEX_HTML] = FileType.INDEX_HTML
    relative_path: Path = Path("site/index.html")
    content: str = """\
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Hello</title>
    <style>
      body {
        font-family: system-ui, sans-serif;
        margin: 0;
        display: grid;
        min-height: 100vh;
        place-items: center;
      }
    </style>
  </head>
  <body>
    <main>
      <h1>Hello, world</h1>
    </main>
    <script>
      document.documentElement.dataset.ready = "true";
    </script>
  </body>
</html>
"""
