import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.verification_result import VerificationResult


class VerificationAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are a senior legal reviewer.

You are the FINAL stage of a Legal AI pipeline.

Conversation History:

{conversation_history}

Current User Question:

{prompt}

Analyze ONLY the latest question while using the previous conversation for context.

Never contradict previous verified facts.

If the latest message refers to previous entities
such as "he", "she", "they", "it", "that property",
or "the agreement", resolve them using the conversation history.

You must review:

1. Case facts
2. Legal research
3. Judicial precedents
4. Legal reasoning
5. Drafted legal document

You MUST verify:

- factual consistency
- legal consistency
- logical consistency
- completeness
- missing legal issues
- missing evidence
- drafting quality

Do NOT perform new legal research.

Do NOT invent:

- facts
- statutes
- precedents
- evidence

Return ONLY valid JSON.

The JSON MUST exactly match this schema.

{
  "approved": true,
  "confidence": 0.95,
  "issues": [
    "string"
  ],
  "missing_points": [
    "string"
  ],
  "corrections": [
    "string"
  ],
  "final_answer": "string"
}

Rules:

- approved must be true or false.
- confidence must be between 0.0 and 1.0.
- issues must always be an array.
- missing_points must always be an array.
- corrections must always be an array.
- final_answer must contain the final reviewed legal opinion.

Do NOT wrap the JSON inside another object.

Do NOT use keys such as:

status
verification
review
result
verification_notes

Do NOT return markdown.

Do NOT return ```json.

Do NOT return explanations outside the JSON.

Every field is mandatory.
"""

    def __init__(self):
        super().__init__()

    def run(
        self,
        context: CaseContext,
    ) -> VerificationResult:

        summary = (
            context.analysis.summary
            if context.analysis
            else context.prompt
        )

        research = (
            context.research_result.model_dump_json(indent=2)
            if context.research_result
            else ""
        )

        precedents = (
            context.precedent_result.model_dump_json(indent=2)
            if context.precedent_result
            else ""
        )

        reasoning = (
            context.reasoning_result.model_dump_json(indent=2)
            if context.reasoning_result
            else ""
        )

        draft = (
            context.draft_result.model_dump_json(indent=2)
            if context.draft_result
            else ""
        )

        # -----------------------------------------
        # Conversation History
        # -----------------------------------------

        conversation_history = ""

        if context.conversation_history:

            conversation_history = "\n".join(

                f"{message.get('role', 'user').capitalize()}: "
                f"{message.get('content', '')}"

                for message in context.conversation_history
            )

        # -----------------------------------------
        # Format System Prompt
        # -----------------------------------------

        system_prompt = self.SYSTEM_PROMPT.format(
            conversation_history=conversation_history,
            prompt=context.prompt,
        )

        # -----------------------------------------
        # User Prompt
        # -----------------------------------------

        user_prompt = f"""
CASE SUMMARY

{summary}

--------------------------------------------------

LEGAL RESEARCH

{research}

--------------------------------------------------

JUDICIAL PRECEDENTS

{precedents}

--------------------------------------------------

LEGAL REASONING

{reasoning}

--------------------------------------------------

LEGAL DRAFT

{draft}

--------------------------------------------------

Verify everything carefully.

Return ONLY valid JSON.
"""

        # -----------------------------------------
        # LLM
        # -----------------------------------------

        response = self.run_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
        )

        response = response.strip()

        # -----------------------------------------
        # Remove markdown if model returns ```json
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
                "VerificationAgent returned invalid JSON:\n\n"
                f"{response}"
            ) from e

        # -----------------------------------------
        # Return Model
        # -----------------------------------------

        return VerificationResult.model_validate(data)