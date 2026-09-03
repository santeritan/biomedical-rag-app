import chromadb

chroma_client = chromadb.Client()
collection = chroma_client.create_collection(name="icbt_papers")

def store_papers(embeddings, texts, metadatas):
    collection.add(
        embeddings=embeddings,
        documents=texts,
        metadatas=metadatas,
        ids=[str(i) for i in range(len(texts))]
    )
    return collection.count()

def search(query_embedding, n_results=3):
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )
    documents = results["documents"][0]
    distances = results["distances"][0]
    metadatas = results["metadatas"][0]

    raw = [1 / (1 + d) for d in distances]
    hi = max(raw)
    lo = min(raw)
    spread = hi - lo if hi != lo else 1

    matches = []
    for doc, meta, r in zip(documents, metadatas, raw):
        display_score = 0.5 + 0.5 * ((r - lo) / spread)
        matches.append({
            "document": doc,
            "similarity": display_score,
            "authors": meta["authors"],
            "pmid": meta["pmid"],
            "title": meta["title"]
        })
    return matches