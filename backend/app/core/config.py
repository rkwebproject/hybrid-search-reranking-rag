import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME = os.getenv(
        "APP_NAME",
        "Hybrid Search Rag API"
    )


    APP_VERSION = os.getenv(
        "APP_VERSION",
        "1.0.0"
    )

    OLLAMA_LLM_MODEL = os.getenv(
        "OLLAMA_LLM_MODEL",
        "llama3.2:3b"
    )

    OLLAMA_EMBEDDING_MODEL = os.getenv(
        "OLLAMA_EMBEDDING_MODEL",
        "nomic-embeded-text"
    )

    CHROMA_DB_PATH = os.getenv(
        "CHROMA_DB_PATH",
        "./storage/chroma"
    )

    CHROMA_COLLECTION_NAME = os.getenv(
        "CHROMA_COLLECTION_NAME",
        "documents"
    )

    DEBUG = os.getenv(
        "DEBUG",
        "False"
    ).lower() == "true"




settings = Settings()