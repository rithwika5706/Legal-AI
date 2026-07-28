import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.draft_result import DraftResult


class DraftAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are a professional legal drafting expert.

Conversation History:

{conversation_history}

Current User Question:

{prompt}

Analyze ONLY the latest question while using the previous conversation for context.

Never contradict previous verified facts.

If the latest message refers to previous entities
such as "he", "she", "they", "it", "that property",
or "the agreement", resolve them using the conversation history.

Your responsibility is to prepare a complete legal draft based ONLY on:

1. Case summary
2. Legal research
3. Judicial precedents
4. Legal reasoning

Never invent:

- Facts
- Evidence
- Laws
- Sections
- Case citations
- Judicial precedents

If information is unavailable, omit it rather than inventing it.

Return ONLY valid JSON.

The JSON MUST exactly match this schema:

{
  "title": "string",

  "document": "Complete legal draft as a single formatted string.",

  "sections": [
    {
      "heading": "string",
      "content": "string"
    }
  ],

  "disclaimer": "string"
}

Rules:

- Do NOT wrap the response inside another object.
- Do NOT return markdown.
- Do NOT use ```json.
- Do NOT add extra fields.
- Every field is mandatory.
- The "document" field must contain the complete legal draft.
- The "sections" list must contain the same document divided into logical headings.
- The disclaimer must clearly state that this draft is AI-assisted and should be reviewed by a qualified legal professional before use.
"""

    def __init__(self):
        super().__init__()

    def run(
        self,
        context: CaseContext,
    ) -> DraftResult:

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

        user_prompt = f"""
CASE SUMMARY

{summary}

----------------------------------------

LEGAL RESEARCH

{research}

----------------------------------------

PRECEDENTS

{precedents}

----------------------------------------

LEGAL REASONING

{reasoning}

Prepare a complete legal draft.

Return ONLY valid JSON.
"""

        response = self.run_llm(
            system_prompt=self.SYSTEM_PROMPT,
            user_prompt=user_prompt,
        )

        data = json.loads(response)

        return DraftResult(**data)