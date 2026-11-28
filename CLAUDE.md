Always use pydantic BaseModel instead of dict as a type returned from a method or accepted to the method unless there is no other way to represent the data.

Project needs to be class focuses with no functions unless explicitly allowed by the user.

All used classes, except Protocols must be pydantic BaseModel subclasses unless explicitly allowed by the user. With arbitrary types not allowed and NON PYDANTIC and only non-pydantic classes, like coming from third party packages marked with InstanceOf[NonPydanticClass] for compliance.

## Shared agentic config

`.claude/` is a normal project folder. Shared agentic config comes from submodules, added at initialization:

- `.claude/shared/{hooks,skills,agents,commands}`: plugins (`agentic-*`), enabled through `.claude/settings.json`.
- `.claude/rules/shared`: rules (`agentic-rules`), loaded automatically.

Changes that apply to every project go to the matching `agentic-*` repo. Project-specific settings, rules, skills and memories stay in this repository's `.claude/`. Memories and CLAUDE.md content are project-specific unless the user explicitly asks to share them.
