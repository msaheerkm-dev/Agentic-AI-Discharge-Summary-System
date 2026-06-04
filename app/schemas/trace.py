from pydantic import BaseModel
from typing import Any


class TraceStep(BaseModel):

    step: int

    agent: str

    reasoning: str

    action: str

    tool: str

    tool_input: Any

    tool_output: Any

    next_action: str

    status: str