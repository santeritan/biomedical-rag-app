from corpus import fetch_papers
from embeddings import embed_documents, embed_query
from vectorstore import store_papers, search
from generate import generate_answer

# Build the corpus and index it
corpus = fetch_papers("internet-based cognitive behavioral therapy")
print(f"Fetched {len(corpus)} papers")

texts = [paper["title"] + " " + paper["abstract"] for paper in corpus]
embeddings = embed_documents(texts)
count = store_papers(embeddings, texts)
print(f"Stored {count} papers")

# Answer a question
question = "Does online therapy work for depression?"
query_embedding = embed_query(question)
retrieved = search(query_embedding)
answer = generate_answer(question, retrieved)

print(f"\nQuestion: {question}\n")
print("=== ANSWER ===")
print(answer)