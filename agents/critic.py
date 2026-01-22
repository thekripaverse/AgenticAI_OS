from agentic_ai_os.core.schemas import AgentResponse, Decision, StepResult


class CriticAgent:
    """
    Responsible for evaluating execution results and deciding next action.
    """

    name = "CriticAgent"

    def evaluate(
        self,
        goal: str,
        step: str,
        execution_result: StepResult
    ) -> AgentResponse:
        """
        Evaluate the result of a single executed step.
        """

        reasoning, action, parameters = self._analyze(step, execution_result)

        decision = Decision(
            reasoning=reasoning,
            action=action,
            parameters=parameters
        )

        return AgentResponse(
            agent_name=self.name,
            goal=goal,
            decision=decision,
            result=execution_result
        )

    def _analyze(self, step: str, result: StepResult):
        """
        Rule-based critique logic.
        """

        # Case 1: Hard failure
        if not result.success:
            return (
                f"The step '{step}' failed due to error: {result.error}. "
                "Retrying may resolve transient issues.",
                "retry_step",
                {"reason": result.error}
            )

        # Case 2: Success but empty or weak output
        if not result.output or len(result.output.strip()) == 0:
            return (
                f"The step '{step}' returned no meaningful output. "
                "This indicates incomplete execution.",
                "retry_step",
                {"reason": "Empty output"}
            )

        # Case 3: Acceptable success
        return (
            f"The step '{step}' executed successfully with meaningful output.",
            "accept_step",
            None
        )
