from models.case_context import CaseContext

class ConversationSummarizer:

    @staticmethod
    def summarize(context: CaseContext) -> str:

        parts: list[str] = []

        # ----------------------------------------------------
        # Facts
        # ----------------------------------------------------

        if context.analysis and context.analysis.summary:

            parts.append(
                f"Case Summary:\n{context.analysis.summary}"
            )

        # ----------------------------------------------------
        # Legal Domain
        # ----------------------------------------------------

        if (
            context.classification
            and context.classification.primary_domain
        ):

            parts.append(
                f"Legal Domain:\n{context.classification.primary_domain}"
            )

        # ----------------------------------------------------
        # Missing Information
        # ----------------------------------------------------

        if (
            context.missing_information
            and context.missing_information.missing_items
        ):

            parts.append(
                "Missing Information:\n"
                + ", ".join(context.missing_information.missing_items)
            )

        # ----------------------------------------------------
        # Reasoning
        # ----------------------------------------------------

        if (
            context.reasoning_result
            and context.reasoning_result.reasoning
        ):

            reasoning = context.reasoning_result.reasoning.strip()

            if reasoning:
                parts.append(
                    f"Legal Reasoning:\n{reasoning}"
                )

        # ----------------------------------------------------
        # Final Advice
        # ----------------------------------------------------

        if context.final_response:

            response = context.final_response.strip()

            if response:
                parts.append(
                    f"Previous Advice:\n{response}"
                )

        if not parts:
            return "No conversation summary available."

        return "\n\n".join(parts)
