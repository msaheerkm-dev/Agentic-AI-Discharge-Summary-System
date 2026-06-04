import json
from pathlib import Path


class TraceLogger:

    def __init__(self):

        self.steps = []

    def add_step(
        self,
        agent,
        reasoning,
        action,
        tool,
        tool_input,
        tool_output,
        next_action,
        status
    ):

        self.steps.append(
            {
                "step": len(self.steps) + 1,
                "agent": agent,
                "reasoning": reasoning,
                "action": action,
                "tool": tool,
                "tool_input": tool_input,
                "tool_output": tool_output,
                "next_action": next_action,
                "status": status
            }
        )

    def save(
        self,
        patient_id: str
    ):

        Path(
            "data/traces"
        ).mkdir(
            parents=True,
            exist_ok=True
        )

        file_path = (
            f"data/traces/{patient_id}_trace.json"
        )

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.steps,
                f,
                indent=4
            )