from rag.loader import LegalDocumentLoader
from rag.splitter import LegalDocumentSplitter


def main():

    loader = LegalDocumentLoader()
    docs = loader.load()

    splitter = LegalDocumentSplitter()

    chunks = splitter.split(docs)

    print(f"\nTotal Chunks: {len(chunks)}")

    print("\nMetadata:")
    print(chunks[0].metadata)

    print("\nChunk Preview:\n")
    print(chunks[0].page_content)


if __name__ == "__main__":
    main()