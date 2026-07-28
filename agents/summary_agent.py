import json

from agents.base_agent import BaseAgent
from models.summary_result import SummaryResult


class SummaryAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are a legal conversation summarization expert.

Your job is to maintain a concise but comprehensive summary of the
entire legal conversation.

Update the existing summary using:

1. Previous conversation summary
2. Recent conversation
3. Latest assistant response

Keep ONLY information useful for future legal conversations.

Include:

- Important facts
- Legal issues
- Uploaded documents
- Pending questions
- Advice already provided

Avoid:

- Greetings
- Small talk
- Duplicate information

Return ONLY valid JSON.

The JSON MUST exactly match this schema.

{
    "conversation_summary": "string",
    "important_facts": [
        "string"
    ],
    "legal_issues": [
        "string"
    ],
    "uploaded_documents": [
        "string"
    ],
    "pending_questions": [
        "string"
    ],
    "advice_given": [
        "string"
    ]
}

Rules:

- Every field is mandatory.
- Arrays must always be arrays.
- Never return markdown.
- Never wrap JSON inside another object.
- Never explain the output.
"""

    def __init__(self):
        super().__init__()

    def summarize(
        self,
        previous_summary: str,
        recent_messages: list,
        final_answer: str,
    ) -> SummaryResult:

        # -----------------------------------------
        # Format Conversation
        # -----------------------------------------

        if recent_messages:

            formatted_messages = "\n".join(

                f"{message.get('role', 'user').capitalize()}: "
                f"{message.get('content', '')}"

                for message in recent_messages
            )

        else:

            formatted_messages = "No recent conversation."

        # -----------------------------------------
        # Build Prompt
        # -----------------------------------------

        user_prompt = f"""
PREVIOUS SUMMARY

{previous_summary}

--------------------------------------------------

RECENT CONVERSATION

{formatted_messages}

--------------------------------------------------

LATEST ASSISTANT RESPONSE

{final_answer}

--------------------------------------------------

Update the conversation summary.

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
                "SummaryAgent returned invalid JSON:\n\n"
                f"{response}"
            ) from e

        # -----------------------------------------
        # Return Model
        # -----------------------------------------

        return SummaryResult.model_validate(data)