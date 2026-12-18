
import requests


OLLAMA_URL = "http://localhost:11434/api/embed"


def test_embedding():

    payload = {
        "model": "nomic-embed-text",
        "input": "This is my first RAG project."
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    data = response.json()

    embedding = data["embeddings"][0]

    print("Embedding successful!")
    print("Dimensions:", len(embedding))
    print("First 5 values:", embedding[:5])

    assert len(embedding) == 768


if __name__ == "__main__":
    test_embedding()
