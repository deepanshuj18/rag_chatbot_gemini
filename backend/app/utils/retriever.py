from typing import Any, Dict, List, Optional

from pinecone import Pinecone

from ..core.config import settings


class PineconeRetriever:
    def __init__(self) -> None:
        if not settings.pinecone_api_key:
            raise RuntimeError("PINECONE_API_KEY is not set")
        if not settings.pinecone_index:
            raise RuntimeError("PINECONE_INDEX is not set")
        self.pc = Pinecone(api_key=settings.pinecone_api_key)
        self.index = self.pc.Index(settings.pinecone_index)

    async def upsert(self, chunks: List[Dict[str, Any]], namespace: Optional[str] = None) -> None:
        vectors = [
            {
                "id": c["id"],
                "values": c["values"],
                "metadata": c["metadata"],
            }
            for c in chunks
        ]
        # pinecone client is sync; call directly
        self.index.upsert(vectors=vectors, namespace=namespace)

    async def search(
        self,
        query_text: str,
        top_k: int = 8,
        namespace: Optional[str] = None,
        metadata_filter: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        # Need embedding for query
        from .embeddings import EmbeddingsService

        embed = EmbeddingsService()
        [query_vec] = await embed.embed_texts([query_text])

        result = self.index.query(
            vector=query_vec,
            top_k=top_k,
            include_metadata=True,
            namespace=namespace,
            filter=metadata_filter,
        )

        out: List[Dict[str, Any]] = []
        for match in result.matches or []:
            out.append({
                "id": match.id,
                "score": match.score,
                "metadata": match.metadata or {},
            })
        return out


