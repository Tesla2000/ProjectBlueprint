from pydantic import BaseModel, ConfigDict, Field, PositiveInt


class PythonVersion(BaseModel):
    model_config = ConfigDict(frozen=True)
    major: int = Field(3, ge=2, le=3)
    minor: PositiveInt
    patch: PositiveInt | None = None

    def __str__(self) -> str:
        base = f"{self.major}.{self.minor}"
        return base if self.patch is None else f"{base}.{self.patch}"
