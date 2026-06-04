from app.tools.trace_instance import trace_logger



class ConflictAgent:

    def run(self, state):

        conflicts = []

        diagnoses = state["extracted_data"].get(
            "secondary_diagnoses",
            []
        )

        if len(set(diagnoses)) != len(diagnoses):

            conflicts.append(
                {
                    "type": "diagnosis_conflict",
                    "message": "Potential diagnosis conflict"
                }
            )

        state["conflicts"] = conflicts

        state["conflicts_checked"] = True

        trace_logger.add_step(
            agent="ConflictAgent",
            reasoning="Check for conflicting information",
            action="Conflict Detection",
            tool="Internal Rules",
            tool_input=diagnoses,
            tool_output=conflicts,
            next_action="SafetyAgent",
            status="success"
        )

        return state