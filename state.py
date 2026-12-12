from typing import Any, TypedDict
class TalentMarketState(TypedDict, total=False):
    """
    Shared state for the Talent Market Scout AI workflow.

    Each LangGraph node reads from and updates this state.
    """

    # User request
    user_request: str
    job_title: str
    location: str
    experience_level: str

    # Request clarification
    clarification_needed: bool
    clarification_question: str
    clarification_response: str

    # Job search
    search_query: str
    job_results: list[dict[str, Any]]
    total_jobs_found: int

    # Market analysis
    demand_analysis: dict[str, Any]
    salary_analysis: dict[str, Any]
    skills_analysis: dict[str, Any]
    market_insights: dict[str, Any]

    # Final report
    final_report: dict[str, Any]
    report_markdown: str

    # Workflow tracking
    errors: list[str]
    status: str
