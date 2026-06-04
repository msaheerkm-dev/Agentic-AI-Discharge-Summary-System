from app.tools.medication_compare import (
    MedicationCompareTool
)

from app.tools.trace_instance import trace_logger


class MedicationAgent:

    def run(self, state):

        admission = state["extracted_data"].get(
            "admission_medications",
            []
        )

        discharge = state["extracted_data"].get(
            "discharge_medications",
            []
        )

        changes = MedicationCompareTool.compare(
            admission,
            discharge
        )

        state["medication_changes"] = changes

        state["medication_checked"] = True

        trace_logger.add_step(
            agent="MedicationAgent",
            reasoning="Compare medications",
            action="Medication Reconciliation",
            tool="MedicationCompareTool",
            tool_input={
                "admission": admission,
                "discharge": discharge
            },
            tool_output=changes,
            next_action="ConflictAgent",
            status="success"
        )

        return state