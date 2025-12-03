import chromadb

def retrieve_context(query):
    client = chromadb.Client()
    collection = client.get_or_create_collection("legal_docs")
    results = collection.query(query_texts=[query], n_results=3)
    return " ".join(results["documents"][0]) if results["documents"] else ""
