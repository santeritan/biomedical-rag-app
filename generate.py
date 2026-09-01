import anthropic
from config import ANTHROPIC_API_KEY

claude = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def generate_answer(question, retrieved_docs):
    context = "\n\n".join(f"[Paper {i+1}]: {doc}" for i, doc in enumerate(retrieved_docs))

    prompt = f"""You are a biomedical research assistant. Answer the question using ONLY the papers provided below. 
If the papers do not contain enough information to answer, say so clearly. 
Cite which paper(s) you used by their number.

Papers:
{context}

Question: {question}

Answer:"""

    message = claude.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text