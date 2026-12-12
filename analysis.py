
import re
from collections import Counter
from statistics import mean, median

from schemas import (
    JobResult,
    DemandAnalysis,
    SalaryAnalysis,
    SkillsAnalysis,
)


# Common skills and keywords to identify in job descriptions
TECHNICAL_SKILLS = [
    "python", "sql", "machine learning", "deep learning",
    "artificial intelligence", "nlp", "pytorch", "tensorflow",
    "scikit-learn", "pandas", "numpy", "excel", "power bi",
    "tableau", "aws", "azure", "gcp", "docker", "kubernetes",
    "fastapi", "streamlit", "langchain", "generative ai",
    "llm", "data visualization", "spark", "postgresql",
]

SOFT_SKILLS = [
    "communication", "problem solving", "teamwork",
    "leadership", "analytical thinking", "critical thinking",
    "collaboration", "adaptability", "time management",
]


def extract_skills(jobs: list[JobResult]) -> dict:
    """Extract skills mentioned in job descriptions."""

    descriptions = " ".join(
        job.description.lower() for job in jobs
    )

    technical_counts = Counter()
    soft_counts = Counter()

    for skill in TECHNICAL_SKILLS:
        pattern = rf"(?<!\w){re.escape(skill)}(?!\w)"
        matches = re.findall(pattern, descriptions)

        if matches:
            technical_counts[skill] = len(matches)

    for skill in SOFT_SKILLS:
        pattern = rf"(?<!\w){re.escape(skill)}(?!\w)"
        matches = re.findall(pattern, descriptions)

        if matches:
            soft_counts[skill] = len(matches)

    return {
        "technical_skills": technical_counts.most_common(10),
        "soft_skills": soft_counts.most_common(5),
    }


def analyze_demand(jobs: list[JobResult]) -> DemandAnalysis:
    """Analyze observed job listing volume."""

    total = len(jobs)

    if total == 0:
        level = "Unknown"
    elif total < 5:
        level = "Low"
    elif total < 15:
        level = "Moderate"
    elif total < 30:
        level = "High"
    else:
        level = "Very High"

    return DemandAnalysis(
        total_jobs=total,
        demand_level=level,
        demand_insight=(
            f"Found {total} job listings in the retrieved dataset. "
            f"The observed listing volume is classified as {level}."
        ),
    )


def analyze_salary(jobs: list[JobResult]) -> SalaryAnalysis:
    """
    Calculate salary statistics from available listings.

    Adzuna salary values may be annual, monthly or hourly.
    Do not combine them until their periods are normalized.
    """

    salary_values = []

    for job in jobs:
        low = job.salary_min
        high = job.salary_max

        if low is not None and high is not None:
            if low > 0 and high > 0 and high >= low:
                salary_values.append((low + high) / 2)
        elif low is not None and low > 0:
            salary_values.append(low)
        elif high is not None and high > 0:
            salary_values.append(high)

    if not salary_values:
        return SalaryAnalysis(
            jobs_with_salary=0,
            salary_insight="No usable salary information was available.",
        )

    return SalaryAnalysis(
        average_salary=round(mean(salary_values), 2),
        median_salary=round(median(salary_values), 2),
        minimum_salary=round(min(salary_values), 2),
        maximum_salary=round(max(salary_values), 2),
        currency="INR",
        jobs_with_salary=len(salary_values),
        salary_insight=(
            f"Salary information was available for "
            f"{len(salary_values)} job listings. "
            "Figures are unnormalized and should not be "
            "compared until salary periods are verified."
        ),
    )


def analyze_skills(jobs: list[JobResult]) -> SkillsAnalysis:
    """Create a structured skills analysis."""

    extracted = extract_skills(jobs)

    technical = [
        skill for skill, count in extracted["technical_skills"]
    ]

    soft = [
        skill for skill, count in extracted["soft_skills"]
    ]

    return SkillsAnalysis(
        technical_skills=technical,
        tools_and_platforms=[],
        soft_skills=soft,
        emerging_skills=[],
        skills_insight=(
            "Skills are ranked by keyword frequency in the "
            "retrieved job descriptions, not by unique employer count."
        ),
    )


def run_market_analysis(jobs: list[JobResult]) -> dict:
    """Run all deterministic market analysis functions."""

    return {
        "demand": analyze_demand(jobs).model_dump(),
        "salary": analyze_salary(jobs).model_dump(),
        "skills": analyze_skills(jobs).model_dump(),
    }
