
import requests
from typing import Any

from config import (
    ADZUNA_APP_ID,
    ADZUNA_APP_KEY,
    ADZUNA_COUNTRY,
    validate_adzuna_config,
)

from schemas import JobResult


ADZUNA_BASE_URL = "https://api.adzuna.com/v1/api/jobs"


def search_jobs(
    job_title: str,
    location: str = "",
    results_per_page: int = 20,
    page: int = 1,
) -> list[JobResult]:
    """
    Search job listings using the Adzuna API.

    Returns validated JobResult objects.
    """

    validate_adzuna_config()

    url = (
        f"{ADZUNA_BASE_URL}/{ADZUNA_COUNTRY}/search/{page}"
    )

    params = {
        "app_id": ADZUNA_APP_ID,
        "app_key": ADZUNA_APP_KEY,
        "what": job_title,
        "where": location,
        "results_per_page": results_per_page,
        "content-type": "application/json",
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=30,
        )

        response.raise_for_status()
        data = response.json()

        jobs: list[JobResult] = []

        for item in data.get("results", []):
            job = JobResult(
                job_title=item.get("title") or "Not specified",
                company=item.get("company", {}).get("display_name")
                or "Not specified",
                location=item.get("location", {}).get("display_name")
                or "Not specified",
                description=item.get("description") or "",
                salary_min=item.get("salary_min"),
                salary_max=item.get("salary_max"),
                currency="INR",
                redirect_url=item.get("redirect_url"),
                created=item.get("created"),
            )

            jobs.append(job)

        return jobs

    except requests.exceptions.Timeout as exc:
        raise RuntimeError(
            "Adzuna API request timed out."
        ) from exc

    except requests.exceptions.HTTPError as exc:
        raise RuntimeError(
            f"Adzuna API returned an HTTP error: {exc}"
        ) from exc

    except requests.exceptions.RequestException as exc:
        raise RuntimeError(
            f"Unable to connect to Adzuna API: {exc}"
        ) from exc

    except ValueError as exc:
        raise RuntimeError(
            "Adzuna returned an invalid JSON response."
        ) from exc


def get_job_search_summary(
    jobs: list[JobResult],
) -> dict[str, Any]:
    """Generate a basic summary of retrieved job listings."""

    return {
        "total_jobs_found": len(jobs),
        "companies": list(
            dict.fromkeys(job.company for job in jobs)
        ),
        "locations": list(
            dict.fromkeys(job.location for job in jobs)
        ),
    }

def deduplicate_jobs(jobs: list[JobResult]) -> list[JobResult]:
    """
    Remove duplicate job listings using job title,
    company, and location.
    """

    unique_jobs = []
    seen = set()

    for job in jobs:
        key = (
            job.job_title.strip().lower(),
            job.company.strip().lower(),
            job.location.strip().lower(),
        )

        if key not in seen:
            seen.add(key)
            unique_jobs.append(job)

    return unique_jobs
