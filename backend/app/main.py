from fastapi import FastAPI


app = FastAPI(
    title = "Hybrid Search RAG API",
    description = "Hybrid Search  and Ranking RAG system",
    version = "1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Hybrid RAG Search API is running"
    }

@app.get("/health")
def health():
    return {
        "stats": "healthy"
    }


