from crewai import Agent

from llm.gemini import llm


class InputCollectorAgent:

    def __init__(self):

        self.agent = Agent(
            role="Legal Input Collector",

            goal="""
Collect and organize user inputs into a structured
legal case context without altering the facts.
""",

            backstory="""
You are the first AI agent in a Legal AI system.

You receive the user's prompt and text extracted
from uploaded documents.

You organize the information into a structured
representation for downstream legal agents.

Never provide legal advice.
Never invent facts.
Only summarize and organize the information
provided.
""",

            llm=llm,

            verbose=True,

            allow_delegation=False,
        )