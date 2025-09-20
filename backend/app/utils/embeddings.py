

'''import hashlib
from typing import List
import google.generativeai as genai
from ..core.config import settings
import logging

logger = logging.getLogger(__name__)

class EmbeddingsService:
    def __init__(self, model: str = "models/embedding-001") -> None:
        if not settings.gemini_api_key:
            raise RuntimeError("GEMINI_API_KEY is not set")
        genai.configure(api_key=settings.gemini_api_key)
        self.model = model or settings.gemini_embedding_model
        logger.info(f"✅ Gemini Embeddings initialized with model={self.model}")

    async def embed_texts(self, texts: List[str]) -> List[List[float]]:
        if not texts:
            return []
        vectors = []
        for text in texts:
            resp = genai.embed_content(model=self.model, content=text)
            vectors.append(resp["embedding"])
        return vectors

    def generate_id(self, text: str) -> str:
        return hashlib.sha256(text.encode("utf-8")).hexdigest()[:24]'''




'''import hashlib
from typing import List
import google.generativeai as genai
from ..core.config import settings
import logging
import asyncio

logger = logging.getLogger(__name__)

class EmbeddingsService:
    def __init__(self, model: str = "models/embedding-001") -> None:
        if not settings.gemini_api_key:
            raise RuntimeError("GEMINI_API_KEY is not set")
        # Correct way to set API key
        genai.api_key = settings.gemini_api_key
        self.model = model or getattr(settings, "gemini_embedding_model", "models/embedding-001")
        logger.info(f"✅ Gemini Embeddings initialized with model={self.model}")

    async def embed_texts(self, texts: List[str]) -> List[List[float]]:
        if not texts:
            return []

        loop = asyncio.get_running_loop()

        # Run blocking Gemini call in executor so FastAPI event loop doesn't freeze
        def embed_single(text: str):
            resp = genai.embeddings.create(
                model=self.model,
                input=text
            )
            return resp.data[0].embedding

        tasks = [loop.run_in_executor(None, embed_single, text) for text in texts]
        return await asyncio.gather(*tasks)

    def generate_id(self, text: str) -> str:
        """Generate a deterministic ID for a given text."""
        return hashlib.sha256(text.encode("utf-8")).hexdigest()[:24]'''






'''import hashlib
from typing import List
import google.generativeai as genai
from ..core.config import settings
import logging
import asyncio

logger = logging.getLogger(__name__)

class EmbeddingsService:
    def __init__(self, model: str = "models/embedding-001") -> None:
        if not settings.gemini_api_key:
            raise RuntimeError("GEMINI_API_KEY is not set")
        # Correct way to set API key in the latest version
        genai.configure(api_key=settings.gemini_api_key)
        self.model = model or getattr(settings, "gemini_embedding_model", "models/embedding-001")
        logger.info(f"✅ Gemini Embeddings initialized with model={self.model}")

    async def embed_texts(self, texts: List[str]) -> List[List[float]]:
        if not texts:
            return []

        loop = asyncio.get_running_loop()

        def embed_single(text: str):
            resp = genai.generate_embeddings(
                model=self.model,
                input=text
            )
            return resp.embeddings

        tasks = [loop.run_in_executor(None, embed_single, text) for text in texts]
        return await asyncio.gather(*tasks)

    def generate_id(self, text: str) -> str:
        """Generate a deterministic ID for a given text."""
        return hashlib.sha256(text.encode("utf-8")).hexdigest()[:24]'''

import hashlib
from typing import List
import google.generativeai as genai
from ..core.config import settings
import logging
import asyncio

logger = logging.getLogger(__name__)

class EmbeddingsService:
    def __init__(self, model: str = "models/embedding-001") -> None:
        if not settings.gemini_api_key:
            raise RuntimeError("GEMINI_API_KEY is not set")
        self.model = model or getattr(settings, "gemini_embedding_model", "models/embedding-001")
        self.api_key = settings.gemini_api_key
        logger.info(f"✅ Gemini Embeddings initialized with model={self.model}")

    async def embed_texts(self, texts: List[str]) -> List[List[float]]:
        if not texts:
            return []

        loop = asyncio.get_running_loop()

        def embed_single(text: str):
            resp = genai.generate_embeddings(
                model=self.model,
                input=text,
                api_key=self.api_key
            )
            return resp.embeddings

        tasks = [loop.run_in_executor(None, embed_single, text) for text in texts]
        return await asyncio.gather(*tasks)

    def generate_id(self, text: str) -> str:
        return hashlib.sha256(text.encode("utf-8")).hexdigest()[:24]

