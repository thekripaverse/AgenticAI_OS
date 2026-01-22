from typing import List
from agentic_ai_os.core.schemas import AgentResponse, Decision


class PlannerAgent:
    """
    Responsible for breaking a goal into executable steps.
    """

    name = "PlannerAgent"

    def create_plan(self, goal: str) -> AgentResponse:
        """
        Create a step-by-step plan from a high-level goal.
        """

        reasoning = (
            "To achieve the goal, it must be broken down into ordered, "
            "independent steps that can be executed sequentially."
        )

        steps = self._decompose_goal(goal)

        decision = Decision(
            reasoning=reasoning,
            action="create_plan",
            parameters={"steps": steps}
        )

        return AgentResponse(
            agent_name=self.name,
            goal=goal,
            decision=decision
        )

    def _decompose_goal(self, goal: str) -> List[str]:
        """
        Very simple deterministic planner.
        This will be upgraded later.
        """

        goal = goal.lower()

        if "research" in goal:
            return [
                "Search for relevant information",
                "Summarize key findings",
                "Organize results into a clear structure"
            ]

        if "code" in goal or "program" in goal:
            return [
                "Understand the problem requirements",
                "Design the solution approach",
                "Write the code",
                "Test and debug the code"
            ]

        # Default fallback
        return [
            "Clarify the objective",
            "Break the task into steps",
            "Execute each step",
            "Validate final output"
        ]
