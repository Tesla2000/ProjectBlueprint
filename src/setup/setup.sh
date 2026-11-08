#!/usr/bin/env bash
set -e

if ! command -v lean-ctx > /dev/null; then
    echo "lean-ctx is not installed. See https://leanctx.com/docs/getting-started" >&2
    exit 1
fi

git init
git branch -M main

uv sync

uv run pre-commit autoupdate

git add .
git commit -m "Initial commit"

git submodule add -b main git@github.com:Tesla2000/ai-knowledge.git .claude
git submodule add -b main https://github.com/Tesla2000/devcontainer .devcontainer

uv run pre-commit install --hook-type pre-commit --hook-type pre-push

lean-ctx wrap claude
