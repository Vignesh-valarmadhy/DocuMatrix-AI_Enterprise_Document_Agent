from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "DocuMatrix AI"
    API_V1_STR: str = "/api/v1"
    
    # Databases & Queues
    POSTGRES_URI: str = "postgresql://admin:admin123@localhost:5432/documatrix_db"
    QDRANT_HOST: str = "localhost"
    QDRANT_PORT: int = 6333
    REDIS_URL: str = "redis://localhost:6379/0"
    RABBITMQ_URL: str = "amqp://guest:guest@localhost:5672//"
    
    # LLM Settings (Ollama)
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3.2:3b"
    OLLAMA_EMBED_MODEL: str = "nomic-embed-text"
    
    # Upload storage directory
    UPLOAD_DIR: str = "storage/uploads"

    class Config:
        case_sensitive = True

settings = Settings()
