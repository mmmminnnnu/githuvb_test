import json

from agent_tools import ToolRegistry
from agent_tools.adapters.mcp_server import McpAdapter
from agent_tools.tools.example_echo import EchoInput, echo  # noqa: F401  (registers)
from agent_tools import default_registry


async def test_list_and_call():
    server = McpAdapter().build(default_registry)
    tools = await server.list_tools()
    echo_tool = next(t for t in tools if t.name == "echo")
    assert set(echo_tool.input_schema["properties"]) == {"text", "times"}
    result = await server.call_tool("echo", {"text": "hi", "times": 2})
    assert "hi hi" in json.dumps(result.model_dump(mode="json"))
