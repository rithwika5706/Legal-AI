from crewai import Agent

from llm import llm


class BaseAgent:

    def create_agent(
        self,
        role: str,
        goal: str,
        backstory: str,
    ):

        return Agent(
            role=role,
            goal=goal,
            backstory=backstory,
            llm=llm,
            verbose=True,
            allow_delegation=False,
        )