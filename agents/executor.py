from agentic_ai_os.core.schemas import AgentResponse, Decision, StepResult
from agentic_ai_os.tools import TOOL_REGISTRY


class ExecutorAgent:
    """
    Responsible for executing a single step using available tools.
    """

    name = "ExecutorAgent"

    def execute_step(self, goal: str, step: str) -> AgentResponse:
        """
        Execute a single step.
        """

        reasoning = (
            f"The step '{step}' requires execution using an appropriate tool. "
            "The executor selects a tool based on the nature of the step."
        )

        tool_name, parameters = self._select_tool(step)

        decision = Decision(
            reasoning=reasoning,
            action=tool_name,
            parameters=parameters
        )

        if tool_name not in TOOL_REGISTRY:
            result = StepResult(
                success=False,
                error=f"Tool '{tool_name}' not found"
            )
        else:
            tool = TOOL_REGISTRY[tool_name]
            output = tool.execute(parameters)

            if "error" in output and output["error"]:
                result = StepResult(
                    success=False,
                    error=output["error"]
                )
            else:
                result = StepResult(
                    success=True,
                    output=str(output.get("output"))
                )

        return AgentResponse(
            agent_name=self.name,
            goal=goal,
            decision=decision,
            result=result
        )

    def _select_tool(self, step: str):
        """
        Simple rule-based tool selection.
        This will be upgraded later.
        """

        step_lower = step.lower()

        if "code" in step_lower or "calculate" in step_lower:
            return "python", {
                "code": "result = 'Code execution placeholder'"
            }

        if "file" in step_lower or "save" in step_lower:
            return "file", {
                "action": "write",
                "path": "output.txt",
                "content": "Executor wrote this file."
            }

        # Default: no-op shell echo
        return "shell", {
            "command": f"echo Executing step: {step}"
        }
