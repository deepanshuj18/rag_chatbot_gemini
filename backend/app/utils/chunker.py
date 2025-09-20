from typing import Iterable, List


class Chunker:
    def __init__(self, chunk_tokens: int = 500, overlap_tokens: int = 50) -> None:
        self.chunk_tokens = chunk_tokens
        self.overlap_tokens = overlap_tokens

    def _tokenize(self, text: str) -> List[str]:
        # Simple whitespace tokenization as a proxy for tokens
        return text.split()

    def _detokenize(self, tokens: Iterable[str]) -> str:
        return " ".join(tokens)

    def chunk_text(self, text: str) -> List[str]:
        tokens = self._tokenize(text)
        if not tokens:
            return []
        step = max(1, self.chunk_tokens - self.overlap_tokens)
        chunks: List[str] = []
        for start in range(0, len(tokens), step):
            end = start + self.chunk_tokens
            chunk = self._detokenize(tokens[start:end])
            if chunk.strip():
                chunks.append(chunk)
        return chunks


