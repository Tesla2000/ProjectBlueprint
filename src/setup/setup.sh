#!/usr/bin/env bash
set -e

git init
git branch -M main

uv sync

uv run pre-commit autoupdate

git add .
git commit -m "Initial commit"

git submodule add -b main git@github.com:Tesla2000/ai-knowledge.git .claude
git submodule add -b main git@github.com:Tesla2000/devcontainer.git .devcontainer

# pre-commit refuses to install while a local core.hooksPath is set; clear a stale one first
git config --local --unset-all core.hooksPath || true
uv run pre-commit install --hook-type pre-commit --hook-type pre-push
