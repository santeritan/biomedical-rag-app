import chromadb

chroma_client = chromadb.Client()
collection = chroma_client.create_collection(name="icbt_papers")

def store_papers(embeddings, texts):
    collection.add(
        embeddings=embeddings,
        documents=texts,
        ids=[str(i) for i in range(len(texts))]
    )
    return collection.count()

def search(query_embedding, n_results=3):
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )
    return results["documents"][0]