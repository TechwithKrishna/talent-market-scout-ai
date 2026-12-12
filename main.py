
from uuid import uuid4

from langgraph.types import Command
from graph import talent_market_graph


def run_market_scout(
    job_title="",
    location="",
    experience_level="Not specified",
    user_request="",
    thread_id=None,
):
    """
    Start the Talent Market Scout workflow.

    Returns the workflow state. If information is missing,
    the result will contain an interruption for clarification.
    """

    if not user_request:
        user_request = (
            f"Analyze the {job_title or 'requested'} job market "
            f"in {location or 'the requested location'}."
        )

    if thread_id is None:
        thread_id = str(uuid4())

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    initial_state = {
        "user_request": user_request,
        "job_title": job_title,
        "location": location,
        "experience_level": experience_level,
        "job_results": [],
        "errors": [],
        "status": "started",
    }

    result = talent_market_graph.invoke(
        initial_state,
        config=config,
    )

    return {
        "thread_id": thread_id,
        "result": result,
    }


def resume_market_scout(thread_id, clarification):
    """
    Resume the paused workflow after the user provides
    the missing information.
    """

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    result = talent_market_graph.invoke(
        Command(resume=clarification),
        config=config,
    )

    return {
        "thread_id": thread_id,
        "result": result,
    }


def main():
    """Run the application through the terminal."""

    print("=" * 55)
    print("       TALENT MARKET SCOUT AI")
    print("       AI-Powered Talent Intelligence")
    print("=" * 55)

    job_title = input("\nEnter job title: ").strip()
    location = input("Enter location: ").strip()

    experience_level = input(
        "Enter experience level (optional): "
    ).strip() or "Not specified"

    try:
        response = run_market_scout(
            job_title=job_title,
            location=location,
            experience_level=experience_level,
        )

        thread_id = response["thread_id"]
        result = response["result"]

        # Handle human clarification if required.
        while result.get("__interrupt__"):

            interruption = result["__interrupt__"][0]

            print("\nCLARIFICATION REQUIRED")
            print(interruption.value.get("message", ""))

            updated_title = input("Job title: ").strip()
            updated_location = input("Location: ").strip()

            updated_experience = input(
                "Experience level (optional): "
            ).strip()

            clarification = {
                "job_title": updated_title,
                "location": updated_location,
                "experience_level": (
                    updated_experience or experience_level
                ),
            }

            response = resume_market_scout(
                thread_id=thread_id,
                clarification=clarification,
            )

            result = response["result"]

        print("\nWORKFLOW STATUS:", result.get("status"))

        if result.get("final_report"):
            print("\nFINAL MARKET REPORT")
            print("-" * 55)

            for key, value in result["final_report"].items():
                print(f"\n{key.upper()}:")
                print(value)

        if result.get("errors"):
            print("\nERRORS:")

            for error in result["errors"]:
                print(error)

        if not result.get("final_report") and not result.get("errors"):
            print("\nNo final report was generated.")

    except Exception as exc:
        print(f"\nApplication error: {exc}")


if __name__ == "__main__":
    main()
