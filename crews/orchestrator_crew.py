from agents.orchestrator_agent import OrchestratorAgent
from models.execution_plan import ExecutionPlan


class OrchestratorCrew:

    def __init__(self):
        self.agent = OrchestratorAgent()

    def run(
        self,
        prompt: str,
        history: list,
    ) -> ExecutionPlan:

        return self.agent.plan(
            prompt=prompt,
            history=history,
        )