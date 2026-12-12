
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt

from state import TalentMarketState

from nodes import (
    validate_request_node,
    search_jobs_node,
    analyze_market_node,
    generate_report_node,
)


# --------------------------------------------------
# 1. HUMAN-IN-THE-LOOP CLARIFICATION NODE
# --------------------------------------------------

def clarify_request_node(
    state: TalentMarketState,
) -> dict:
    """
    Pause the workflow and request missing information.

    The workflow resumes when the user supplies
    the missing job details.
    """

    response = interrupt({
        "message": state.get(
            "clarification_question",
            "Please provide the missing job details.",
        ),
        "required_fields": [
            "job_title",
            "location",
        ],
    })

    if not isinstance(response, dict):
        return {
            "status": "invalid_clarification_response",
            "errors": [
                "Clarification response must be a dictionary."
            ],
        }

    updates = {}

    for field in (
        "job_title",
        "location",
        "experience_level",
    ):
        value = response.get(field)

        if isinstance(value, str) and value.strip():
            updates[field] = value.strip()

    if not updates.get("job_title") or not updates.get("location"):
        return {
            **updates,
            "status": "awaiting_clarification",
            "errors": [
                "A valid job title and location are required."
            ],
        }

    return {
        **updates,
        "clarification_response": str(response),
        "clarification_needed": False,
        "status": "clarification_completed",
    }


# --------------------------------------------------
# 2. CONDITIONAL ROUTING FUNCTIONS
# --------------------------------------------------

def route_after_validation(
    state: TalentMarketState,
) -> str:
    """Decide whether clarification is required."""

    if state.get("clarification_needed"):
        return "clarify"

    return "search"


def route_after_clarification(
    state: TalentMarketState,
) -> str:
    """Continue only when clarification is valid."""

    if state.get("status") == "clarification_completed":
        return "search"

    return "end"


def route_after_search(
    state: TalentMarketState,
) -> str:
    """Stop if job search failed."""

    if state.get("status") == "jobs_retrieved":
        return "analyze"

    return "end"


def route_after_analysis(
    state: TalentMarketState,
) -> str:
    """Continue only when analysis succeeds."""

    if state.get("status") == "analysis_completed":
        return "generate"

    return "end"


# --------------------------------------------------
# 3. BUILD LANGGRAPH WORKFLOW
# --------------------------------------------------

def build_graph():
    """Create and compile the Talent Market Scout workflow."""

    builder = StateGraph(TalentMarketState)

    # Register nodes
    builder.add_node("validate", validate_request_node)
    builder.add_node("clarify", clarify_request_node)
    builder.add_node("search", search_jobs_node)
    builder.add_node("analyze", analyze_market_node)
    builder.add_node("generate", generate_report_node)

    # Entry point
    builder.add_edge(START, "validate")

    # Request validation routing
    builder.add_conditional_edges(
        "validate",
        route_after_validation,
        {
            "clarify": "clarify",
            "search": "search",
        },
    )

    # Human clarification routing
    builder.add_conditional_edges(
        "clarify",
        route_after_clarification,
        {
            "search": "search",
            "end": END,
        },
    )

    # Job search routing
    builder.add_conditional_edges(
        "search",
        route_after_search,
        {
            "analyze": "analyze",
            "end": END,
        },
    )

    # Analysis routing
    builder.add_conditional_edges(
        "analyze",
        route_after_analysis,
        {
            "generate": "generate",
            "end": END,
        },
    )

    # Final node
    builder.add_edge("generate", END)

    # Checkpointing enables pause and resume
    memory = MemorySaver()

    return builder.compile(
        checkpointer=memory
    )


# --------------------------------------------------
# 4. CREATE GRAPH INSTANCE
# --------------------------------------------------

talent_market_graph = build_graph()
