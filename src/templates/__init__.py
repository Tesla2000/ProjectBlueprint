from typing import Annotated

from pydantic import Discriminator

from src.templates.cli_package import CliPackage
from src.templates.package import PythonPackage
from src.templates.static_site import StaticSite

AnyTemplate = Annotated[
    PythonPackage | CliPackage | StaticSite, Discriminator("type")
]

__all__ = [
    "AnyTemplate",
    "CliPackage",
    "PythonPackage",
    "StaticSite",
]
