from rag.loader import LegalDocumentLoader


loader = LegalDocumentLoader()

docs = loader.load()

print()

print("Total Pages:", len(docs))

print()

print(docs[0].metadata)

print()

print(docs[0].page_content[:500])