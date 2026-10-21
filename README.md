# agent-tools

AI Agent 도구를 하나의 형식으로 정의하고, 어댑터로 각 프로토콜(현재: MCP)에 노출합니다.

## 도구 작성 규칙
- 입력은 Pydantic 모델로 정의합니다 (`model_json_schema()`로 JSON Schema 자동 생성).
- 이름은 snake_case, 설명은 필수입니다 (`@tool(description=...)` 또는 docstring).
- 핸들러는 입력 모델을 받아 JSON 직렬화 가능한 값을 반환합니다. 실패는 `ToolError`로 올립니다.

```python
from pydantic import BaseModel, Field
from agent_tools import tool

class EchoInput(BaseModel):
    text: str = Field(description="Text to echo back")

@tool(EchoInput, description="Echo the given text.")
def echo(args: EchoInput) -> str:
    return args.text
```

## MCP 서버로 노출
```python
from agent_tools import default_registry
from agent_tools.adapters.mcp_server import McpAdapter

McpAdapter().build(default_registry).run()  # stdio
```

## 테스트 (Windows)
```
py -m pip install -e .[dev]
py -m pytest
```

새 제공자(Anthropic/OpenAI 등)는 `adapters/`에 `Adapter` 구현을 추가하면 됩니다.
