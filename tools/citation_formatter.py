from models.citation import Citation


class CitationFormatter:

    @staticmethod
    def markdown(citations: list[Citation]):

        if not citations:
            return ""

        output = "## References\n\n"

        for citation in citations:

            line = f"- **{citation.title}**"

            if citation.section:
                line += f" | Section {citation.section}"

            if citation.page:
                line += f" | Page {citation.page}"

            line += f"\n  Source: {citation.source}"

            output += line + "\n"

        return output