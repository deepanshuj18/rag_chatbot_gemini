from ..schemas.query import QueryRequest, QueryResponse, SourceItem
from ..utils.intent import classify_intent
from ..utils.llm import LLMService
from ..utils.retriever import PineconeRetriever
from ..utils.memory import memory


class QueryService:
    def __init__(self) -> None:
        self.retriever = PineconeRetriever()
        self.llm = LLMService()

    async def answer_query(self, payload: QueryRequest) -> QueryResponse:
        intent = classify_intent(payload.query, payload.domain_preference)

        retrieved = await self.retriever.search(
            payload.query,
            top_k=8,
            namespace=intent["namespace"],
            metadata_filter=intent.get("filter"),
        )

        context_blocks = [r["metadata"].get("text_excerpt", "") for r in retrieved]

        history = memory.get(payload.user_id)
        history_text = "\n".join([f"User: {u}\nAssistant: {a}" for u, a in history]) if history else ""
        if history_text:
            context_blocks.insert(0, f"Conversation History:\n{history_text}")

        prompt = self.llm.build_prompt(payload.query, context_blocks, intent["label"])
        answer, confidence, followups = await self.llm.answer(prompt)

        sources = [
            SourceItem(
                source=r["metadata"].get("source", ""),
                doc_title=r["metadata"].get("doc_title"),
                page=r["metadata"].get("page"),
                text_excerpt=r["metadata"].get("text_excerpt"),
                score=r.get("score"),
            )
            for r in retrieved
        ]

        if not answer:
            answer = "Not found in documents."

        # Save to memory
        memory.add(payload.user_id, payload.query, answer)

        return QueryResponse(answer=answer, sources=sources, confidence=confidence, followups=followups)


