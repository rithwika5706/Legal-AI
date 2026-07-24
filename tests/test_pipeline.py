from rag.pipeline import LegalRAG


def main():

    rag = LegalRAG()


    query = """
    What is the punishment for murder
    under Bharatiya Nyaya Sanhita?
    """


    context = rag.search(query)


    print(context)



if __name__ == "__main__":
    main()