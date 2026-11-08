from __future__ import annotations

from collections.abc import Mapping
from typing import Annotated, Literal

from pydantic import Field

from src.files import (
    DeploymentGuide,
    DeployScript,
    IndexHtml,
    StackYaml,
)
from src.files._base import FileBase
from src.templates._base import Template
from src.templates._type import TemplateType


def _default_deploy_script(
    data: Mapping[str, object],  # ignore
) -> Annotated[DeployScript, TypeError]:
    domain = data["domain"]
    if not isinstance(domain, str):
        msg = f"{domain=} is not an instance of str"
        raise TypeError(msg)
    return DeployScript(domain=domain)


class StaticSite(Template):
    type: Literal[TemplateType.STATIC_SITE] = TemplateType.STATIC_SITE
    domain: str
    index_html: IndexHtml | None = IndexHtml()
    stack_yaml: StackYaml | None = StackYaml()
    deploy_script: DeployScript | None = Field(
        default_factory=_default_deploy_script
    )
    deployment_guide: DeploymentGuide | None = DeploymentGuide()

    @property
    def files(self) -> tuple[FileBase, ...]:
        return (
            *super().files,
            *filter(
                None,
                (
                    self.index_html,
                    self.stack_yaml,
                    self.deploy_script,
                    self.deployment_guide,
                ),
            ),
        )
