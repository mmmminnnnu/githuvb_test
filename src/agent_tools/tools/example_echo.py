from pydantic import BaseModel, Field

from ..core.decorator import tool


class EchoInput(BaseModel):
    text: str = Field(description="Text to echo back")
    times: int = Field(default=1, ge=1, le=5, description="How many times to repeat")


@tool(EchoInput, description="Echo the given text, optionally repeated.")
def echo(args: EchoInput) -> str:
    return " ".join([args.text] * args.times)
