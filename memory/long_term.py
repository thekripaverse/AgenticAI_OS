import json
from pathlib import Path
from typing import List
from agentic_ai_os.core.schemas import AgentResponse


class LongTermMemory:
    """
    Persists agent interactions across runs.
    """

    def __init__(self, storage_path: str = "memory_store.json"):
        self.path = Path(storage_path)
        self._initialize_store()

    def _initialize_store(self):
        if not self.path.exists():
            self.path.write_text(json.dumps([]))

    def store(self, response: AgentResponse):
        data = json.loads(self.path.read_text())
        data.append(response.model_dump())
        self.path.write_text(json.dumps(data, indent=2))

    def load_all(self) -> List[dict]:
        return json.loads(self.path.read_text())
