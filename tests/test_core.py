import pytest
from pydantic import BaseModel, ValidationError

from agent_tools import Tool, ToolRegistry, tool


class In(BaseModel):
    x: int


def test_schema_is_json_schema():
    t = Tool("add_one", "adds one", In, lambda a: a.x + 1)
    assert t.input_schema["properties"]["x"]["type"] == "integer"
    assert t.call({"x": 1}) == 2


def test_bad_name_and_empty_description_rejected():
    with pytest.raises(ValueError):
        Tool("BadName", "d", In, lambda a: a)
    with pytest.raises(ValueError):
        Tool("ok_name", "  ", In, lambda a: a)


def test_duplicate_rejected():
    r = ToolRegistry()
    r.register(Tool("a_tool", "d", In, lambda a: a))
    with pytest.raises(ValueError):
        r.register(Tool("a_tool", "d", In, lambda a: a))


def test_validation_error_on_bad_input():
    t = Tool("a_tool", "d", In, lambda a: a)
    with pytest.raises(ValidationError):
        t.call({"x": "nope"})


def test_decorator_registers_with_docstring_fallback():
    r = ToolRegistry()

    @tool(In, registry=r)
    def my_tool(a: In):
        """does a thing"""
        return a.x

    assert r.get("my_tool").description == "does a thing"
