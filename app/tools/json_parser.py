import json
import re


def parse_json_response(response: str):

    try:

        cleaned = re.sub(
            r"```json|```",
            "",
            response
        ).strip()

        return json.loads(cleaned)

    except Exception as e:

        print(f"JSON Parse Error: {e}")

        print("\nRAW RESPONSE:")
        print(response)

        return {}