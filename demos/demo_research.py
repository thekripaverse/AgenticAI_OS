from agentic_ai_os.agents.planner import PlannerAgent


def main():
    print("\n===== RESEARCH DEMO START =====\n")

    planner = PlannerAgent()

    response = planner.create_plan(
        goal="Research how Fibonacci numbers are calculated and outline the approach"
    )

    print(response.model_dump_json(indent=2))

    print("\n===== RESEARCH DEMO END =====\n")


if __name__ == "__main__":
    main()
