from typing import List
from agentic_ai_os.core.schemas import AgentResponse


class ShortTermMemory:
    """
    Stores agent responses for the current task execution.
    """

    def __init__(self):
        self._events: List[AgentResponse] = []

    def add(self, response: AgentResponse):
        self._events.append(response)

    def get_all(self) -> List[AgentResponse]:
        return self._events

    def clear(self):
        self._events.clear()
