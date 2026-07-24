from typing import List

from langchain_core.documents import Document


class LegalContextBuilder:
    """
    Converts retrieved legal documents into LLM-ready context.
    """

    def __init__(self):
        pass


    def build(
        self,
        documents: List[Document],
    ) -> str:

        if not documents:
            return "No relevant legal documents found."


        context_parts = []


        for index, doc in enumerate(documents, start=1):

            metadata = doc.metadata


            source = metadata.get(
                "title",
                "Unknown Source"
            )

            category = metadata.get(
                "category",
                "Unknown Category"
            )

            page = metadata.get(
                "page",
                "Unknown Page"
            )


            section = metadata.get(
                "section",
                ""
            )


            block = f"""
==============================
SOURCE {index}

Category:
{category}

Document:
{source}

Section:
{section}

Page:
{page}


CONTENT:

{doc.page_content}

==============================
"""

            context_parts.append(block)


        return "\n".join(context_parts)