from pydantic import BaseModel, ConfigDict


class Dependency(BaseModel):
    model_config = ConfigDict(frozen=True)
    name: str
    constraint: str = ""

    def __str__(self) -> str:
        return f"{self.name}{self.constraint}"
