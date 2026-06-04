from app.tools.drug_interaction import (
    DrugInteractionTool
)

from app.tools.trace_instance import trace_logger


class SafetyAgent:

    def run(self, state):

        flags = []

        data = state["extracted_data"]

        required_fields = [
            "patient_name",
            "principal_diagnosis"
        ]

        for field in required_fields:

            if not data.get(field):

                flags.append(
                    f"Missing: {field}"
                )

        discharge_meds = data.get(
            "discharge_medications",
            []
            )

        interactions = (
            DrugInteractionTool.check(
                discharge_meds
                )
)

        flags.extend(interactions)

        state["safety_flags"] = flags

        state["safety_checked"] = True

        trace_logger.add_step(
            agent="SafetyAgent",
            reasoning="Check missing data and risks",
            action="Safety Review",
            tool="DrugInteractionTool",
            tool_input=discharge_meds,
            tool_output=flags,
            next_action="SummaryAgent",
            status="success"
        )

        return state