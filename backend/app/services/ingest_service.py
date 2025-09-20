from typing import List
import fitz  # PyMuPDF
from fastapi import UploadFile

from ..utils.chunker import Chunker
from ..utils.embeddings import EmbeddingsService
from ..utils.retriever import PineconeRetriever


class IngestService:
    def __init__(self) -> None:
        self.chunker = Chunker()
        self.embeddings = EmbeddingsService()
        self.retriever = PineconeRetriever()

    async def ingest_files(self, files: List[UploadFile]) -> dict:
        total_chunks = 0
        for file in files:
            content = await file.read()
            with fitz.open(stream=content, filetype="pdf") as doc:
                all_text_pages: list[tuple[int, str]] = []
                for page_index in range(len(doc)):
                    page = doc.load_page(page_index)
                    text = page.get_text("text")
                    all_text_pages.append((page_index + 1, text))

                doc_title = doc.metadata.get("title") or file.filename

            # chunk per doc, carrying page metadata
            chunks: list[dict] = []
            for page_num, text in all_text_pages:
                for chunk_text in self.chunker.chunk_text(text):
                    chunks.append(
                        {
                            "text": chunk_text,
                            "metadata": {
                                "source": file.filename,
                                "doc_title": doc_title,
                                "page": page_num,
                                "text_excerpt": chunk_text[:200],
                            },
                        }
                    )

            if not chunks:
                continue

            vectors = await self.embeddings.embed_texts([c["text"] for c in chunks])
            for idx, vec in enumerate(vectors):
                chunks[idx]["id"] = self.embeddings.generate_id(chunks[idx]["text"])
                chunks[idx]["values"] = vec

            await self.retriever.upsert(chunks)
            total_chunks += len(chunks)

        return {"ingested_chunks": total_chunks, "status": "success"}


