import re
from dataclasses import dataclass
from typing import Any, Callable

from pydantic import BaseModel

NAME_PATTERN = re.compile(r"^[a-z][a-z0-9_]*$")


class ToolError(Exception):
    """Standard failure type for tool handlers."""


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    input_model: type[BaseModel]
    handler: Callable[[Any], Any]

    def __post_init__(self) -> None:
        if not NAME_PATTERN.match(self.name):
            raise ValueError(f"tool name must be snake_case: {self.name!r}")
        if not self.description.strip():
            raise ValueError(f"tool {self.name!r} requires a description")

    @property
    def input_schema(self) -> dict[str, Any]:
        return self.input_model.model_json_schema()

    def call(self, arguments: dict[str, Any]) -> Any:
        return self.handler(self.input_model.model_validate(arguments))
