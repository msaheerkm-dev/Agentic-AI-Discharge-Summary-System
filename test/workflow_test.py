from app.graph.workflow import workflow

state = {

    "patient_id": "test",

    "raw_text": """
    Patient Name: John Doe

    Principal Diagnosis:
    Pneumonia

    Admission Medications:
    Aspirin

    Discharge Medications:
    Aspirin
    Metformin
    """,

    "extracted_data": {},

    "medication_changes": [],

    "medication_checked": False,

    "conflicts": [],

    "conflicts_checked": False,

    "safety_flags": [],

    "safety_checked": False,

    "summary": {},

    "trace": [],

    "conflicts_checked": False,

    "safety_checked": False,

    "iteration_count": 0
}

result = workflow.invoke(state)

print(result)