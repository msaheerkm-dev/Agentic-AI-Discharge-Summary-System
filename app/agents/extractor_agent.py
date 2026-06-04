import json

from app.services.llm_service import llm_service
from app.prompts.extraction_prompt import EXTRACTION_PROMPT
from app.tools.trace_instance import trace_logger
from app.tools.json_parser import parse_json_response



class ExtractorAgent:

    def run(self, state):

        prompt = f"""
        {EXTRACTION_PROMPT}

        DOCUMENT:

        {state["raw_text"]}
        """

        response = llm_service.invoke(prompt)

        print("\n===== RAW LLM RESPONSE =====")
        print(response)
        print("===========================\n")

        extracted = parse_json_response(
            response
        )

        state["extracted_data"] = extracted

        trace_logger.add_step(
            agent="ExtractorAgent",
            reasoning="Extract structured clinical facts",
            action="LLM Extraction",
            tool="GPT",
            tool_input="Patient Notes",
            tool_output=extracted,
            next_action="MedicationAgent",
            status="success"
        )

        return state

