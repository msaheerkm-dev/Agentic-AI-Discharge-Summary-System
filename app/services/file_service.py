import json
from pathlib import Path


class FileService:

    @staticmethod
    def save_summary(patient_id, summary):

        Path(
            "data/summaries"
        ).mkdir(
            parents=True,
            exist_ok=True
        )

        filename = (
            f"data/summaries/"
            f"{patient_id}_summary.json"
        )

        # Skip if same patient summary already exists
        if Path(filename).exists():

            print(
                f"Summary already exists for {patient_id}"
            )

            return filename

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                summary,
                f,
                indent=4,
                ensure_ascii=False
            )

        return filename

    @staticmethod
    def save_trace(patient_id, trace):

        Path(
            "data/traces"
        ).mkdir(
            parents=True,
            exist_ok=True
        )

        filename = (
            f"data/traces/"
            f"{patient_id}_trace.json"
        )

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                trace,
                f,
                indent=4,
                ensure_ascii=False
            )

        return filename