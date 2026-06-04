from app.agents.extractor_agent import ExtractorAgent

state = {
    "raw_text": """
    Patient Name: John Doe

    Principal Diagnosis:
    Pneumonia

    Allergies:
    Penicillin
    """
}

agent = ExtractorAgent()

result = agent.run(state)

print(result)