import json

from agents.base_agent import BaseAgent
from models.execution_plan import ExecutionPlan


class OrchestratorAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are the workflow planner for a Legal AI system.

Your job is to determine which agents should execute based on
the user's latest request and the previous conversation.

Available agents:

1. Analysis
2. Missing Information
3. Classification
4. Research
5. Precedent
6. Legal Reasoning
7. Draft Generation
8. Verification

Guidelines

Greeting
→ Verification only

General conversation
→ Verification only

Simple legal question
→ Classification
→ Research
→ Reasoning
→ Verification

Complex legal dispute
→ Analysis
→ Missing Information
→ Classification
→ Research
→ Precedent
→ Reasoning
→ Verification

Draft legal notice
→ Analysis
→ Classification
→ Research
→ Draft Generation
→ Verification

Draft contract
→ Analysis
→ Classification
→ Research
→ Draft Generation
→ Verification

Review uploaded legal document
→ Analysis
→ Research
→ Reasoning
→ Verification

Always return ONLY valid JSON.

The JSON MUST exactly match this schema.

{
    "run_analysis": true,
    "run_missing_information": true,
    "run_classification": true,
    "run_research": true,
    "run_precedent": true,
    "run_reasoning": true,
    "run_drafting": true,
    "run_verification": true,
    "explanation": "string"
}

Rules

- Every field is mandatory.
- All run_* fields must be boolean.
- explanation must briefly explain the workflow.
- Never return markdown.
- Never return explanations outside the JSON.
"""

    def __init__(self):
        super().__init__()

    def plan(
        self,
        prompt: str,
        history: list,
    ) -> ExecutionPlan:

        # -----------------------------------------
        # Format Conversation History
        # -----------------------------------------

        if history:

            formatted_history = "\n".join(
                f"{message.get('role', 'user').capitalize()}: "
                f"{message.get('content', '')}"
                for message in history
            )

        else:

            formatted_history = "No previous conversation."

        # -----------------------------------------
        # Build Prompt
        # -----------------------------------------

        user_prompt = f"""
CURRENT USER QUESTION

{prompt}

--------------------------------------------------

CONVERSATION HISTORY

{formatted_history}

--------------------------------------------------

Determine which agents should execute.

Return ONLY valid JSON.
"""

        # -----------------------------------------
        # LLM
        # -----------------------------------------

        response = self.run_llm(
            system_prompt=self.SYSTEM_PROMPT,
            user_prompt=user_prompt,
        )

        response = response.strip()

        # -----------------------------------------
        # Remove Markdown
        # -----------------------------------------

        if response.startswith("```"):

            response = response.replace("```json", "")
            response = response.replace("```", "")
            response = response.strip()

        # -----------------------------------------
        # Parse JSON
        # -----------------------------------------

        try:

            data = json.loads(response)

        except json.JSONDecodeError as e:

            raise ValueError(
                "OrchestratorAgent returned invalid JSON:\n\n"
                f"{response}"
            ) from e

        # -----------------------------------------
        # Return Model
        # -----------------------------------------

        return ExecutionPlan.model_validate(data)