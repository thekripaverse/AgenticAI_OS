from agentic_ai_os.agents.planner import PlannerAgent


def main():
    print("\n===== PLANNING DEMO START =====\n")

    planner = PlannerAgent()

    response = planner.create_plan(
        goal="Plan the steps required to launch a new mobile application"
    )

    print(response.model_dump_json(indent=2))

    print("\n===== PLANNING DEMO END =====\n")


if __name__ == "__main__":
    main()
