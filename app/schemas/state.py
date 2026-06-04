from typing import TypedDict


class AgentState(TypedDict):

    patient_id: str

    raw_text: str

    extracted_data: dict

    medication_changes: list

    medication_checked: bool

    conflicts: list

    conflicts_checked: bool

    safety_flags: list

    safety_checked: bool

    summary: dict

    trace: list

    iteration_count: int