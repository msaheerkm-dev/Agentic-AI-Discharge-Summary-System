from app.services.llm_service import llm_service

response = llm_service.invoke(
    "Say Hello"
)

print(response)