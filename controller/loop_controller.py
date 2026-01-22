from agentic_ai_os.agents.planner import PlannerAgent
from agentic_ai_os.agents.executor import ExecutorAgent
from agentic_ai_os.agents.critic import CriticAgent
from agentic_ai_os.memory.manager import MemoryManager
from agentic_ai_os.core.config import CONFIG
from agentic_ai_os.core.logger import logger
from agentic_ai_os.core.failure import FailureType, FailureReport
from agentic_ai_os.core.execution import ExecutionStatus
from agentic_ai_os.core.trace import ExecutionTrace

class AgentLoopController:
    """
    Orchestrates Planner → Executor → Critic → Memory
    """

    def __init__(self):
        self.planner = PlannerAgent()
        self.executor = ExecutorAgent()
        self.critic = CriticAgent()
        self.memory = MemoryManager()

    def run(self, goal: str):
        logger.info(f"Starting agent loop for goal: {goal}")
        trace = ExecutionTrace(goal)

        self.memory.reset_task()

        # --- PLANNING ---
        plan_response = self.planner.create_plan(goal)
        self.memory.record(plan_response)
        trace.record(plan_response)
        steps = plan_response.decision.parameters.get("steps", [])

        if not steps:
            failure = FailureReport(
                FailureType.EMPTY_PLAN,
                "Planner returned no executable steps."
            )
            logger.error(str(failure))
            return ExecutionStatus.FAILURE

        # --- EXECUTION ---
        for step_index, step in enumerate(steps):
            logger.info(f"Executing step {step_index + 1}: {step}")

            retries = 0
            step_completed = False

            while retries <= CONFIG.max_retries_per_step:

                execution_response = self.executor.execute_step(goal, step)
                self.memory.record(execution_response)
                trace.record(execution_response)
                critique_response = self.critic.evaluate(
                    goal, step, execution_response.result
                )
                self.memory.record(critique_response)
                trace.record(critique_response)
                action = critique_response.decision.action

                if action == "accept_step":
                    logger.info(f"Step accepted: {step}")
                    step_completed = True
                    break

                if action == "retry_step":
                    retries += 1
                    logger.warning(
                        f"Retrying step '{step}' ({retries}/{CONFIG.max_retries_per_step})"
                    )

                else:
                    failure = FailureReport(
                        FailureType.UNKNOWN_ACTION,
                        f"Critic returned unknown action: {action}"
                    )
                    logger.error(str(failure))
                    return ExecutionStatus.FAILURE

            if not step_completed:
                failure = FailureReport(
                    FailureType.RETRY_LIMIT_EXCEEDED,
                    f"Step '{step}' failed after maximum retries."
                )
                logger.error(str(failure))
                return ExecutionStatus.FAILURE

        logger.info("Goal execution completed successfully.")
        logger.info("Execution trace summary:")
        logger.info(trace.summary())

        return ExecutionStatus.SUCCESS
