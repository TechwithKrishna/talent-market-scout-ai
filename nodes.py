
import json

from langchain_google_genai import ChatGoogleGenerativeAI

from config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    validate_gemini_config,
)

from state import TalentMarketState
from tools import search_jobs
from analysis import run_market_analysis
from schemas import (
    JobResult,
    TalentMarketReport,
)
from prompts import (
    SYSTEM_PROMPT,
    USER_ANALYSIS_PROMPT,
)


# --------------------------------------------------
# 1. REQUEST VALIDATION NODE
# --------------------------------------------------

def validate_request_node(
    state: TalentMarketState,
) -> dict:
    """Check whether the user's request has enough information."""

    user_request = state.get("user_request", "")

    job_title = state.get("job_title", "").strip()
    location = state.get("location", "").strip()

    missing_fields = []

    if not job_title:
        missing_fields.append("job title")

    if not location:
        missing_fields.append("location")

    if missing_fields:
        return {
            "clarification_needed": True,
            "clarification_question": (
                "Please specify your "
                + " and ".join(missing_fields)
                + " so I can search relevant jobs."
            ),
            "status": "awaiting_clarification",
        }

    return {
        "clarification_needed": False,
        "clarification_question": "",
        "status": "request_validated",
    }


# --------------------------------------------------
# 2. JOB SEARCH NODE
# --------------------------------------------------

def search_jobs_node(
    state: TalentMarketState,
) -> dict:
    """Retrieve job listings from Adzuna."""

    try:
        jobs = search_jobs(
            job_title=state["job_title"],
            location=state["location"],
            results_per_page=20,
        )

        return {
            "job_results": [
                job.model_dump() for job in jobs
            ],
            "total_jobs_found": len(jobs),
            "status": "jobs_retrieved",
        }

    except Exception as exc:
        return {
            "job_results": [],
            "total_jobs_found": 0,
            "errors": [str(exc)],
            "status": "search_failed",
        }


# --------------------------------------------------
# 3. MARKET ANALYSIS NODE
# --------------------------------------------------

def analyze_market_node(
    state: TalentMarketState,
) -> dict:
    """Analyze demand, salary and required skills."""

    try:
        jobs = [
            JobResult(**item)
            for item in state.get("job_results", [])
        ]

        analysis = run_market_analysis(jobs)

        return {
            "demand_analysis": analysis["demand"],
            "salary_analysis": analysis["salary"],
            "skills_analysis": analysis["skills"],
            "market_insights": analysis,
            "status": "analysis_completed",
        }

    except Exception as exc:
        return {
            "errors": [str(exc)],
            "status": "analysis_failed",
        }


# --------------------------------------------------
# 4. GEMINI REPORT GENERATION NODE
# --------------------------------------------------

def generate_report_node(
    state: TalentMarketState,
) -> dict:
    """Generate a structured market report using Gemini."""

    try:
        validate_gemini_config()

        llm = ChatGoogleGenerativeAI(
            model=GEMINI_MODEL,
            google_api_key=GEMINI_API_KEY,
            temperature=0.2,
        )

        structured_llm = llm.with_structured_output(
            TalentMarketReport
        )

        job_data = {
            "total_jobs_found": state.get(
                "total_jobs_found", 0
            ),
            "jobs": state.get("job_results", []),
            "deterministic_analysis": state.get(
                "market_insights", {}
            ),
        }

        prompt = USER_ANALYSIS_PROMPT.format(
            user_request=state.get("user_request", ""),
            job_title=state.get("job_title", ""),
            location=state.get("location", ""),
            experience_level=state.get(
                "experience_level", "Not specified"
            ),
            job_data=json.dumps(
                job_data,
                ensure_ascii=False,
            ),
        )

        report = structured_llm.invoke(
            [
                ("system", SYSTEM_PROMPT),
                ("human", prompt),
            ]
        )

        # Preserve deterministic statistics rather than
        # allowing the LLM to invent numerical values.
        report_data = report.model_dump()

        report_data["demand"] = state.get(
            "demand_analysis", {}
        )

        report_data["salary"] = state.get(
            "salary_analysis", {}
        )

        report_data["skills"] = state.get(
            "skills_analysis", {}
        )

        validated_report = TalentMarketReport(
            **report_data
        )

        return {
            "final_report": validated_report.model_dump(),
            "status": "report_generated",
        }

    except Exception as exc:
        return {
            "errors": [str(exc)],
            "status": "report_generation_failed",
        }
