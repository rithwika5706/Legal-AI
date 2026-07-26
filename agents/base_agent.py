import json

from crewai import LLM

class BaseAgent:

    def __init__(self):

        self.llm = LLM(
            model="gemini/gemini-3.1-flash-lite",
            temperature=0.1
        )


    def run_llm(
        self,
        system_prompt: str,
        user_prompt: str
    ):

        prompt = f"""
SYSTEM:
{system_prompt}


USER:
{user_prompt}
"""

        response = self.llm.call(
            prompt
        )

        return response

    def parse_json(self, response):

        if "```json" in response:
            response = response.replace("```json","")
            response = response.replace("```","")

        data=json.loads(response)

        return data