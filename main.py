from fastapi import FastAPI, Header, HTTPException, Depends
from pydantic import BaseModel
from contextlib import asynccontextmanager
from config import API_KEY
from corpus import fetch_papers
from embeddings import embed_documents, embed_query
from vectorstore import store_papers, search
from generate import generate_answer
from fastapi.responses import FileResponse
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi import Request
from fastapi.responses import JSONResponse

limiter = Limiter(key_func=get_remote_address)

# Runs once at startup: build and index the corpus
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Building corpus and index...")
    corpus = fetch_papers("internet-based cognitive behavioral therapy")
    texts = [paper["title"] + " " + paper["abstract"] for paper in corpus]
    metadatas = [
        {"authors": p["authors"], "pmid": p["pmid"], "title": p["title"]}
        for p in corpus
    ]
    embeddings = embed_documents(texts)
    count = store_papers(embeddings, texts, metadatas)
    print(f"Indexed {count} papers. Ready.")
    yield
    # (anything after yield runs at shutdown — nothing needed here)

app = FastAPI(lifespan=lifespan)

app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    lambda request, exc: JSONResponse(
        status_code=429,
        content={"detail": "Rate limit exceeded. Please slow down."}
    )
)

# Defines the shape of an incoming request
from pydantic import BaseModel, Field

class Question(BaseModel):
    question: str = Field(min_length=3, max_length=1000)


@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/")
async def home():
    return FileResponse("static/index.html")

def verify_api_key(x_api_key: str = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")


from fastapi import Depends

@app.post("/ask", dependencies=[Depends(verify_api_key)])
@limiter.limit("10/minute")
async def ask(request: Request, question: Question):
    query_embedding = embed_query(question.question)
    matches = search(query_embedding)
    answer = generate_answer(question.question, matches)

    return {
        "question": question.question,
        "answer": answer,
        "sources": matches
    }


