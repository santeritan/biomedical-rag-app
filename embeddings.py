import voyageai
from config import VOYAGE_API_KEY

vo = voyageai.Client(api_key=VOYAGE_API_KEY)

def embed_documents(texts):
    result = vo.embed(texts, model="voyage-4-lite", input_type="document")
    return result.embeddings

def embed_query(question):
    result = vo.embed([question], model="voyage-4-lite", input_type="query")
    return result.embeddings[0]