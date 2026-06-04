# import os

# from dotenv import load_dotenv

# from langchain_openai import ChatOpenAI

# load_dotenv()


# class LLMService:

#     def __init__(self):

#         self.llm = ChatOpenAI(
#             model="gpt-4o",
#             temperature=0
#         )

#     def invoke(self, prompt: str):

#         response = self.llm.invoke(prompt)

#         return response.content


# llm_service = LLMService()

import os

from dotenv import load_dotenv
from langchain_cohere import ChatCohere

load_dotenv()


class LLMService:

    def __init__(self):

        self.llm = ChatCohere(
            model="command-a-03-2025",
            cohere_api_key=os.getenv("COHERE_API_KEY"),
            temperature=0
        )

    def invoke(self, prompt: str):

        try:

            response = self.llm.invoke(prompt)

            output = response.content

            output = output.strip()

            return output

        except Exception as e:

            print(f"LLM Error: {e}")

            return "{}"

llm_service = LLMService()