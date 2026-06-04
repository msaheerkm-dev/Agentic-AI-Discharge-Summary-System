import json

from app.services.llm_service import llm_service
from app.tools.json_parser import parse_json_response


from app.prompts.summary_prompt import (
    SUMMARY_PROMPT
)

from app.tools.trace_instance import trace_logger


class SummaryAgent:

    def run(self, state):

        prompt = f"""
        {SUMMARY_PROMPT}

        DATA:

        {json.dumps(state["extracted_data"])}

        MEDICATION CHANGES:

        {json.dumps(state["medication_changes"])}

        CONFLICTS:

        {json.dumps(state["conflicts"])}

        SAFETY FLAGS:

        {json.dumps(state["safety_flags"])}
        """

        response = llm_service.invoke(prompt)

        summary = parse_json_response(
            response
            )

        state["summary"] = summary

        trace_logger.add_step(
            agent="SummaryAgent",
            reasoning="Generate discharge summary",
            action="Summary Creation",
            tool="GPT",
            tool_input="Structured Clinical Data",
            tool_output="Summary Generated",
            next_action="END",
            status="success"
        )

        state["trace"] = trace_logger.steps
        
        return state