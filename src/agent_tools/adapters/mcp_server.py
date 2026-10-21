import inspect
from typing import Any

from mcp.server.mcpserver import MCPServer

from ..core.registry import ToolRegistry
from ..core.tool import Tool


def _as_mcp_function(t: Tool):
    """Wrap a Tool in a function whose signature mirrors the input model's fields,
    so the MCP server derives the same flat schema as `Tool.input_schema`."""
    fields = t.input_model.model_fields

    def fn(**kwargs: Any) -> Any:
        return t.call(kwargs)

    fn.__name__ = t.name
    fn.__signature__ = inspect.Signature(  # type: ignore[attr-defined]
        [
            inspect.Parameter(
                n,
                inspect.Parameter.KEYWORD_ONLY,
                default=inspect.Parameter.empty if f.is_required() else f.default,
                annotation=f.annotation,
            )
            for n, f in fields.items()
        ]
    )
    fn.__annotations__ = {n: f.annotation for n, f in fields.items()}
    return fn


class McpAdapter:
    def __init__(self, server_name: str = "agent-tools") -> None:
        self.server_name = server_name

    def build(self, registry: ToolRegistry) -> MCPServer:
        server = MCPServer(self.server_name)
        for t in registry.all():
            server.add_tool(_as_mcp_function(t), name=t.name, description=t.description)
        return server
