from crews.input_collector_crew import InputCollectorCrew
from models.document import Document


def main():

    documents = [
        Document(
            filename="lease.pdf",
            file_type=".pdf",
            source="pdf",
            page=1,
            upload_order=1,
            text="""
Lease Agreement

The tenant paid a security deposit of ₹50,000.

The landlord shall return the deposit
within 30 days after vacating the property.
"""
        ),
        Document(
            filename="chat.txt",
            file_type=".txt",
            source="txt",
            page=1,
            upload_order=2,
            text="""
Landlord:
I will return your deposit next week.

Tenant:
It has already been two months.
"""
        )
    ]

    combined_text = "\n\n".join(
        doc.text for doc in documents
    )

    metadata = {
        "total_files": 2,
        "total_pages": 2
    }

    crew = InputCollectorCrew()

    result = crew.run(
        prompt="My landlord is not returning my security deposit.",
        documents=documents,
        extracted_text=combined_text,
        metadata=metadata,
    )

    print(result.model_dump_json(indent=4))


if __name__ == "__main__":
    main()