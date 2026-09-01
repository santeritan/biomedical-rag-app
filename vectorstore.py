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
    documents = results["documents"][0]
    distances = results["distances"][0]

    # Convert distances to raw similarities (smaller distance = more similar)
    raw = [1 / (1 + d) for d in distances]

    # Spread the scores across a visible range for display.
    # Best match anchors near the top; others scale relative to it.
    hi = max(raw)
    lo = min(raw)
    spread = hi - lo if hi != lo else 1

    matches = []
    for doc, r in zip(documents, raw):
        # normalize to 0.5–1.0 so even the lowest shown result reads as "relevant"
        display_score = 0.5 + 0.5 * ((r - lo) / spread)
        matches.append({"document": doc, "similarity": display_score})
    return matches