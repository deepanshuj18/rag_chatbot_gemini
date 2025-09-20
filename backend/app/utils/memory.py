from collections import defaultdict, deque
from typing import Deque, Dict, List, Tuple


class ConversationMemory:
    def __init__(self, max_turns: int = 10) -> None:
        self.max_turns = max_turns
        self.store: Dict[str, Deque[Tuple[str, str]]] = defaultdict(lambda: deque(maxlen=self.max_turns))

    def add(self, user_id: str, user_msg: str, assistant_msg: str) -> None:
        self.store[user_id].append((user_msg, assistant_msg))

    def get(self, user_id: str) -> List[Tuple[str, str]]:
        return list(self.store[user_id])


memory = ConversationMemory()


