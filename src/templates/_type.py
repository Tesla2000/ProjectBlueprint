from enum import StrEnum, auto


class TemplateType(StrEnum):
    PACKAGE = auto()
    CLI_SCRIPT = auto()
    STATIC_SITE = auto()
