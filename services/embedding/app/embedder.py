import logging
from sentence_transformers import SentenceTransformer

logger = logging.getLogger(__name__)

class LocalEmbedder:
    def __init__(self):
        logger.info("Loading embedding model...")
        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    async def embed_single(self, text: str, input_type: str = "passage"):
        embedding = self.model.encode(text)
        return embedding.tolist()

    async def embed(self, texts, input_type: str = "passage"):
        embeddings = self.model.encode(texts)
        return [e.tolist() for e in embeddings]

    async def embed_query(self, text: str):
        embedding = self.model.encode(text)
        return embedding.tolist()


def get_embedder():
    return LocalEmbedder()