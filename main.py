import json
from pathlib import Path

from app.graph.workflow import workflow

from app.tools.pdf_reader import PDFReader
from app.tools.trace_instance import trace_logger


def run_patient(patient_id: str, folder_path: str):

    raw_text = PDFReader.read_patient_folder(
        folder_path
    )

    initial_state = {

        "patient_id": patient_id,

        "raw_text": raw_text,

        "extracted_data": {},

        "medication_changes": [],

        "conflicts": [],

        "safety_flags": [],

        "summary": {},

        "trace": [],

        "conflicts_checked": False,

        "safety_checked": False,

        "iteration_count": 0
    }

    result = workflow.invoke(initial_state)

    Path(
        "data/summaries"
    ).mkdir(
        exist_ok=True,
        parents=True
    )

    summary_path = (
        f"data/summaries/{patient_id}.json"
    )

    with open(
        summary_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            result["summary"],
            f,
            indent=4
        )

    trace_logger.save(patient_id)

    return result