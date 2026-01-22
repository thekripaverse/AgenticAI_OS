from agentic_ai_os.memory.short_term import ShortTermMemory
from agentic_ai_os.memory.long_term import LongTermMemory
from agentic_ai_os.core.schemas import AgentResponse


class MemoryManager:
    """
    Coordinates short-term and long-term memory.
    """

    def __init__(self):
        self.short_term = ShortTermMemory()
        self.long_term = LongTermMemory()

    def record(self, response: AgentResponse):
        self.short_term.add(response)
        self.long_term.store(response)

    def reset_task(self):
        self.short_term.clear()
