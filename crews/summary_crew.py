from agents.summary_agent import SummaryAgent
from models.summary_result import SummaryResult


class SummaryCrew:

    def __init__(self):
        self.agent = SummaryAgent()

    def run(
        self,
        previous_summary: str,
        recent_messages: list,
        final_answer: str,
    ) -> SummaryResult:

        return self.agent.summarize(
            previous_summary=previous_summary,
            recent_messages=recent_messages,
            final_answer=final_answer,
        )