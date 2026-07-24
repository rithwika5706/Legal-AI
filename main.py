from crews.input_collector_crew import InputCollectorCrew


def main():

    prompt = (
        "My landlord did not return my security deposit."
    )

    files = [
        "data/lease.pdf",
        "data/chat.png",
    ]

    crew = InputCollectorCrew()

    context = crew.run(
        prompt=prompt,
        files=files,
    )

    print("=" * 60)
    print("PROMPT")
    print(context.prompt)

    print("=" * 60)
    print("FILES")

    for doc in context.documents:

        print(
            doc.filename,
            doc.page,
        )

    print("=" * 60)

    print(context.metadata)


if __name__ == "__main__":
    main()