# Migrating from the single `.claude` submodule

Projects used to get all of `.claude/` from one submodule, `Tesla2000/ai-knowledge`.
Shared config now comes from five submodules, one per element type. Project-specific config
stays as ordinary files in the project's `.claude/`.

| Submodule | Path | What it is |
|---|---|---|
| `agentic-hooks` | `.claude/shared/hooks` | plugin: hooks |
| `agentic-skills` | `.claude/shared/skills` | plugin: skills |
| `agentic-agents` | `.claude/shared/agents` | plugin: agents |
| `agentic-commands` | `.claude/shared/commands` | plugin: commands |
| `agentic-rules` | `.claude/rules/shared` | plain rules, loaded automatically |

The four plugins are enabled through `.claude/settings.json`. Memories and `CLAUDE.md` content
stay project-specific.

## What stays in the project

- `.claude/settings.json`: the marketplace and plugin entries, plus project settings.
- `.claude/rules/*.md` (outside `shared/`): project rules.
- `.claude/skills/`, `.claude/agents/`, `.claude/commands/`: project-only skills, agents and
  commands. Give a project skill a name that doesn't clash with a shared one.
- Project hooks: add them to the `hooks` block in `.claude/settings.json` (or
  `settings.local.json` for your own machine). They run alongside the plugin hooks.
- Memories and the project `CLAUDE.md`.

## Steps

Run these from the project root on a branch.

1. **Remove the old submodule, keep its files.** Copy any project-specific files out of
   `.claude/` first. Then:

   ```
   git rm --cached .claude
   git config --file .gitmodules --remove-section submodule..claude 2>/dev/null || true
   rm -rf .claude/.git .git/modules/.claude
   ```

   Remove the `[submodule ".claude"]` block from `.gitmodules` if it is still there.

2. **Add the five shared submodules:**

   ```
   git submodule add -b main git@github.com:Tesla2000/agentic-hooks.git .claude/shared/hooks
   git submodule add -b main git@github.com:Tesla2000/agentic-skills.git .claude/shared/skills
   git submodule add -b main git@github.com:Tesla2000/agentic-agents.git .claude/shared/agents
   git submodule add -b main git@github.com:Tesla2000/agentic-commands.git .claude/shared/commands
   git submodule add -b main git@github.com:Tesla2000/agentic-rules.git .claude/rules/shared
   ```

3. **Write `.claude/settings.json`.** Use the marketplace and plugin entries from the generator's
   `src/files/claude_settings_file.py`. Keep your own settings (permissions, model, theme and
   so on) in the same file. Do not keep the old `hooks` block that pointed at
   `.claude/hooks/*`: the plugin provides those now. Put project-only hooks in a `hooks` block
   of their own.

4. **Remove the old shared copies** that now come from the submodules: `.claude/hooks/`,
   `.claude/skills/` (except project-only skills), `.claude/agents/`, `.claude/commands/`,
   `.claude/topics/`, `.claude/scripts/`, `.claude/index.md`. Keep the project-only files from
   step 1.

5. **Move the user-level `CLAUDE.md` rules into the project.** If `.claude/CLAUDE.md` holds
   personal instructions that apply to every project, add them as `.claude/rules/<name>.md`
   with `paths: ["**"]`. Delete `.claude/CLAUDE.md` once they are there. Memories are not
   shared, so don't move them into any `agentic-*` repo.

6. **Use the updated devcontainer.** The `.devcontainer` submodule must point at the merged
   `main`, which drops `CLAUDE_CONFIG_DIR`. Rebuild the container, so runtime state lives in
   the `claude-config` volume. Post-create initialises the submodules and registers the plugins.

7. **Verify:**

   ```
   git submodule status          # five agentic-* submodules, no .claude entry
   claude plugin list            # four agentic-* plugins enabled
   ```

   Then start a session and check that a shared hook fires, for example the guard blocks an
   edit to `tests/` from a session whose name starts with `implementation`.

## Notes

- **Read-only `settings.json`.** The devcontainer mounts `.claude/settings.json` read-only. You
  cannot edit it from inside the container, and `claude plugin install` with project scope
  fails with `EBUSY`. Edit it on the host, or let post-create install the plugins at user scope.
- **Plugin cache.** Directory-marketplace plugins are copied into the plugin cache. After you
  change a shared submodule, run `claude plugin marketplace update agentic-<name>`, or bump
  `version` in its `plugin.json`.
- **Adding a new shared element.** Changes that apply to every project go to the matching
  `agentic-*` repo. Project-specific changes stay in the project's `.claude/`.
