from typing import Optional, List, Dict
from pydantic import BaseModel, Field


class Decision(BaseModel):
    reasoning: str = Field(..., description="Why the agent chose this action")
    action: Optional[str] = Field(
        None, description="Tool or operation the agent wants to perform"
    )
    parameters: Optional[Dict] = Field(
        None, description="Parameters for the chosen action"
    )


class StepResult(BaseModel):
    success: bool
    output: Optional[str] = None
    error: Optional[str] = None


class AgentResponse(BaseModel):
    agent_name: str
    goal: str
    decision: Decision
    result: Optional[StepResult] = None
