from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams, PointStruct
from langchain_community.embeddings import OllamaEmbeddings
from app.core.config import settings
import uuid
from typing import List, Dict, Any

class VectorStoreService:
    def __init__(self):
        self.client = QdrantClient(host=settings.QDRANT_HOST, port=settings.QDRANT_PORT)
        self.collection_name = "german_documents"
        self.embeddings = OllamaEmbeddings(
            base_url=settings.OLLAMA_BASE_URL,
            model=settings.OLLAMA_EMBED_MODEL
        )
        self._init_collection()

    def _init_collection(self):
        """Creates the Qdrant collection if it does not exist."""
        collections = [c.name for c in self.client.get_collections().collections]
        if self.collection_name not in collections:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=768,  # nomic-embed-text vector size
                    distance=Distance.COSINE
                )
            )

    def store_document_chunks(self, filename: str, chunks: List[Dict[str, Any]]):
        """Generates embeddings and saves document pages to Qdrant."""
        points = []
        for chunk in chunks:
            vector = self.embeddings.embed_query(chunk["text"])
            point_id = str(uuid.uuid4())
            
            points.append(
                PointStruct(
                    id=point_id,
                    vector=vector,
                    payload={
                        "filename": filename,
                        "page": chunk["page"],
                        "text": chunk["text"],
                        "method": chunk.get("method", "native")
                    }
                )
            )
        
        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )
        return len(points)

vector_service = VectorStoreService()