from typing import Any, Protocol

from ..core.registry import ToolRegistry


class Adapter(Protocol):
    """Converts a ToolRegistry into some provider/protocol-specific form."""

    def build(self, registry: ToolRegistry) -> Any: ...
