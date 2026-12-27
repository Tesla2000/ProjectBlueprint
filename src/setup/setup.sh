#!/usr/bin/env bash
set -e

git init
git branch -M main

uv sync

uv run pre-commit autoupdate

git add .
git commit -m "Initial commit"

# shared agentic config: plugins (enabled by .claude/settings.json) and rules
git submodule add -b main git@github.com:Tesla2000/agentic-hooks.git .claude/shared/hooks
git submodule add -b main git@github.com:Tesla2000/agentic-skills.git .claude/shared/skills
git submodule add -b main git@github.com:Tesla2000/agentic-agents.git .claude/shared/agents
git submodule add -b main git@github.com:Tesla2000/agentic-commands.git .claude/shared/commands
git submodule add -b main git@github.com:Tesla2000/agentic-rules.git .claude/rules/shared
git submodule add -b main git@github.com:Tesla2000/devcontainer.git .devcontainer

# shared any-hook modifiers; project-specific ones live in .pre-commit/local-modifiers.json
git submodule add -b main https://github.com/Tesla2000/any-hook-config.git .pre-commit/shared

for path in .claude/shared/hooks .claude/shared/skills .claude/shared/agents .claude/shared/commands .claude/rules/shared .devcontainer .pre-commit/shared; do
  git -C "$path" checkout -B main "origin/main"
done

# pre-commit refuses to install while a local core.hooksPath is set; clear a stale one first
git config --local --unset-all core.hooksPath || true
uv run pre-commit install --hook-type pre-commit --hook-type pre-push
