import chromadb
client = chromadb.Client()
collection = client.create_collection("resume_analysis")

def store_and_search(embeddings):
    collection.add(embeddings=embeddings, ids=["resume", "job"])
    results = collection.query(query_embeddings=[embeddings[0]], n_results=1)
    score = results['distances'][0][0]
    suggestions = "Improve skills section, tailor achievements."
    return score, suggestions