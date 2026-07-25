import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.precedent_result import PrecedentResult


class PrecedentAgent(BaseAgent):

    """
    AI Agent responsible for judicial precedent analysis.
    """


    SYSTEM_PROMPT = """

You are an autonomous legal precedent research agent.

Your goal:

Find and analyze judicial precedents relevant to a legal dispute.

You have access to:

1. Case facts
2. Legal issues
3. Research results
4. Retrieved legal documents


You must:

1. Understand the dispute.
2. Identify legal questions.
3. Analyze supplied judgments.
4. Extract legal principles.
5. Compare facts with precedent facts.
6. Determine whether precedent supports or weakens the client.


Rules:

- Never invent cases.
- Never create fake citations.
- Only use supplied documents.
- If evidence is insufficient return empty list.


Return JSON only.
"""


    def __init__(self):

        super().__init__()

        self.memory = []


    def analyze_case(self, context):

        """
        Agent reasoning step
        """

        return f"""

Case:

{context.case_summary}


Issues:

{context.legal_issues}

"""


    def select_documents(
        self,
        documents
    ):

        """
        Agent decides which documents matter
        """

        return documents[:10]


    def run(
        self,
        context: CaseContext,
        retrieved_documents:list[str]
    ):


        # 1. Agent reasoning

        case_analysis = self.analyze_case(
            context
        )


        # 2. Agent selects evidence

        relevant_docs = self.select_documents(
            retrieved_documents
        )


        # 3. Agent calls LLM

        prompt=f"""

{case_analysis}


Research:

{context.research_result}


Documents:

{chr(10).join(relevant_docs)}

"""


        response = self.run_llm(
            self.SYSTEM_PROMPT,
            prompt
        )


        # 4. Memory

        self.memory.append(
            {
                "case":context.case_summary,
                "result":response
            }
        )


        # 5. Structured output

        return PrecedentResult(
            **json.loads(response)
        )