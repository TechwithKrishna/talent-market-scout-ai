
import requests
from typing import Any

from schemas import JobResult


JOBSFORCE_BASE_URL = "https://jobsforceindia.com/api/public/v1/jobs"


def search_jobs(
    job_title: str,
    location: str = "",
    results_per_page: int = 20,
    page: int = 1,
) -> list[JobResult]:
    """
    Search Indian job listings using the public JobsForce API.

    No API key is required.

    Returns validated JobResult objects compatible with
    the existing Talent Market Scout AI workflow.
    """

    if not job_title or not job_title.strip():
        raise ValueError("Job title cannot be empty.")

    params = {
        "q": job_title.strip(),
        "per_page": max(1, min(results_per_page, 20)),
        "page": max(1, page),
    }

    if location and location.strip():
        params["city"] = location.strip()

    try:
        response = requests.get(
            JOBSFORCE_BASE_URL,
            params=params,
            timeout=30,
        )

        response.raise_for_status()
        data = response.json()

        if not isinstance(data, dict):
            raise ValueError("Unexpected API response format.")

        results = data.get("results", [])

        if not isinstance(results, list):
            raise ValueError("Invalid job results in API response.")

        jobs: list[JobResult] = []

        for item in results:
            if not isinstance(item, dict):
                continue

            hiring = item.get("hiring") or {}
            job_location = item.get("location") or {}
            salary = item.get("salary") or {}

            # Preserve the API's employer attribution.
            company = (
                hiring.get("display")
                or hiring.get("name")
                or "Not specified"
            )

            # Construct a readable location.
            location_parts = [
                job_location.get("city"),
                job_location.get("state"),
                job_location.get("country"),
            ]

            formatted_location = ", ".join(
                dict.fromkeys(
                    part.strip()
                    for part in location_parts
                    if isinstance(part, str) and part.strip()
                )
            ) or "Not specified"

            # Only include salary figures when the API
            # provides a recognized monthly or annual period.
            salary_min = salary.get("min")
            salary_max = salary.get("max")
            salary_period = str(salary.get("period", "")).lower()

            if salary_period == "annual":
                salary_min = (
                    float(salary_min) / 12
                    if salary_min is not None else None
                )
                salary_max = (
                    float(salary_max) / 12
                    if salary_max is not None else None
                )
            elif salary_period != "monthly":
                salary_min = None
                salary_max = None

            # Keep the existing schema unchanged.
            description = "\n\n".join(
                str(value).strip()
                for value in [
                    item.get("summary"),
                    item.get("description"),
                    item.get("requirements"),
                    item.get("responsibilities"),
                ]
                if value and str(value).strip()
            )

            extra_details = []

            if item.get("work_mode"):
                extra_details.append(
                    f"Work mode: {item['work_mode']}"
                )

            if item.get("job_type"):
                extra_details.append(
                    f"Job type: {item['job_type']}"
                )

            experience = item.get("experience") or {}

            if experience.get("label"):
                extra_details.append(
                    f"Experience: {experience['label']}"
                )

            if extra_details:
                description += "\n\n" + "\n".join(extra_details)

            job = JobResult(
                job_title=item.get("title") or "Not specified",
                company=company,
                location=formatted_location,
                description=description,
                salary_min=salary_min,
                salary_max=salary_max,
                currency=salary.get("currency") or "INR",
                redirect_url=(
                    item.get("apply_url")
                    or item.get("url")
                ),
                created=item.get("posted_date"),
            )

            jobs.append(job)

        return deduplicate_jobs(jobs)

    except requests.exceptions.Timeout as exc:
        raise RuntimeError(
            "JobsForce API request timed out."
        ) from exc

    except requests.exceptions.HTTPError as exc:
        raise RuntimeError(
            f"JobsForce API returned an HTTP error: {exc}"
        ) from exc

    except requests.exceptions.RequestException as exc:
        raise RuntimeError(
            f"Unable to connect to JobsForce API: {exc}"
        ) from exc

    except (ValueError, TypeError) as exc:
        raise RuntimeError(
            f"JobsForce returned invalid job data: {exc}"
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


def deduplicate_jobs(
    jobs: list[JobResult],
) -> list[JobResult]:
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
