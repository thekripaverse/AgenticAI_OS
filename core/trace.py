from datetime import datetime
from typing import List, Dict
from agentic_ai_os.core.schemas import AgentResponse


class ExecutionTrace:
    """
    Captures a full, human-readable trace of an agent run.
    """

    def __init__(self, goal: str):
        self.goal = goal
        self.started_at = datetime.utcnow().isoformat()
        self.events: List[Dict] = []

    def record(self, response: AgentResponse):
        self.events.append({
            "timestamp": datetime.utcnow().isoformat(),
            "agent": response.agent_name,
            "goal": response.goal,
            "action": response.decision.action,
            "reasoning": response.decision.reasoning,
            "parameters": response.decision.parameters,
            "result": (
                response.result.model_dump()
                if response.result else None
            )
        })

    def summary(self) -> Dict:
        return {
            "goal": self.goal,
            "started_at": self.started_at,
            "total_events": len(self.events),
            "events": self.events
        }
