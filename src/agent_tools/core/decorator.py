from typing import Any, Callable

from pydantic import BaseModel

from .registry import ToolRegistry, default_registry
from .tool import Tool


def tool(
    input_model: type[BaseModel],
    *,
    name: str | None = None,
    description: str | None = None,
    registry: ToolRegistry | None = None,
) -> Callable[[Callable[[Any], Any]], Callable[[Any], Any]]:
    """Register a handler as a Tool. Name and description default to the function's."""

    def wrap(fn: Callable[[Any], Any]) -> Callable[[Any], Any]:
        (registry or default_registry).register(
            Tool(
                name=name or fn.__name__,
                description=description or (fn.__doc__ or ""),
                input_model=input_model,
                handler=fn,
            )
        )
        return fn

    return wrap
