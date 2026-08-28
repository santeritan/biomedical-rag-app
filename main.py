from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/message")
async def root():
    return {"message": "biomedical rag - coming soon"}

