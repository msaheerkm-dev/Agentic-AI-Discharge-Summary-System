from app.tools.trace_instance import trace_logger


class PlannerAgent:

    def run(self, state):
        
        if not state.get("extracted_data"):
            
            next_action = "extract"

        elif not state.get("medication_checked"):

            next_action = "medication"

        elif not state.get("conflicts_checked"):

            next_action = "conflict"

        elif not state.get("safety_checked"):

            next_action = "safety"

        else:

            next_action = "summary"

        trace_logger.add_step(
            agent="PlannerAgent",
            reasoning="Determine next workflow step",
            action="Route",
            tool="None",
            tool_input={},
            tool_output=next_action,
            next_action=next_action,
            status="success"
        )

        return next_action