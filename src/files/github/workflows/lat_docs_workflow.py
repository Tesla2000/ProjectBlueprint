from pathlib import Path
from typing import Literal

from src.files._base import FileBase
from src.files._types import FileType


class LatDocsWorkflow(FileBase):
    type: Literal[FileType.LAT_DOCS_WORKFLOW] = FileType.LAT_DOCS_WORKFLOW
    relative_path: Path = Path(".github/workflows/lat-docs.yml")
    content: str = """\
name: Update lat.md on Main

permissions:
  contents: write

on:
  push:
    branches: [main]
  workflow_dispatch:

concurrency:
  group: lat-docs-main
  cancel-in-progress: false

jobs:
  update_lat_docs:
    runs-on: ubuntu-latest
    timeout-minutes: 30

    steps:
      - uses: actions/checkout@v4
        with:
          ref: main
          fetch-depth: 0

      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: 24

      - name: Install lat and Claude Code
        run: npm install -g lat.md @anthropic-ai/claude-code

      - name: Check lat.md
        id: lat_check
        run: lat check
        continue-on-error: true

      - name: Update lat.md
        if: steps.lat_check.outcome == 'failure'
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        run: claude --bare -p "The latest commit changed the code and lat.md is out of sync. Run 'lat check', then update the notes in lat.md/ so they describe the current code. Do not modify files outside lat.md/." --allowedTools "Read,Edit,Write,Bash(lat *),Bash(git diff *),Bash(git log *)"

      - name: Commit lat.md changes
        if: steps.lat_check.outcome == 'failure'
        run: |
          git add lat.md
          if git diff --cached --quiet; then
            echo "No lat.md changes to commit"
            exit 0
          fi
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git commit -m "docs: update lat.md [skip ci]"
          git pull --rebase origin main
          git push origin HEAD:main
"""
