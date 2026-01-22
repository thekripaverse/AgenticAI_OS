from agentic_ai_os.core.logger import logger
from agentic_ai_os.controller.loop_controller import AgentLoopController
from agentic_ai_os.core.execution import ExecutionStatus


def main():
    print("\n===== CODING DEMO START =====\n")

    logger.info("Starting coding demo")

    controller = AgentLoopController()

    status = controller.run(
        goal="Write code to calculate Fibonacci numbers"
    )

    print("\nFINAL EXECUTION STATUS:", status)

    if status == ExecutionStatus.SUCCESS:
        print("\nDemo completed successfully.")
    else:
        print("\nDemo failed gracefully.")

    print("\n===== CODING DEMO END =====\n")


if __name__ == "__main__":
    main()
