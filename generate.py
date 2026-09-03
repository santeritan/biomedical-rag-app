import anthropic
from config import ANTHROPIC_API_KEY

claude = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def generate_answer(question, matches):
    # Label each paper by its authors so Claude cites them inline
    context = "\n\n".join(
        f"[{m['authors']}]: {m['document']}" for m in matches
    )

    prompt = f"""You are a biomedical research assistant. Answer the question using ONLY the papers provided below.
Each paper is labelled with its authors in square brackets.
When you use information from a paper, cite it inline in the format (Authors), e.g. (Smith et al.).
If the papers do not contain enough information to answer, say so clearly.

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