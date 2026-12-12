
from typing import Literal

from pydantic import BaseModel, Field, HttpUrl


class JobResult(BaseModel):
    """Validated job listing retrieved from Adzuna."""

    job_title: str
    company: str
    location: str
    description: str = ""
    salary_min: float | None = None
    salary_max: float | None = None
    currency: str = "INR"
    redirect_url: str | None = None
    created: str | None = None


class SalaryAnalysis(BaseModel):
    """Salary insights from collected job listings."""

    average_salary: float | None = None
    median_salary: float | None = None
    minimum_salary: float | None = None
    maximum_salary: float | None = None
    currency: str = "INR"
    jobs_with_salary: int = Field(default=0, ge=0)
    salary_insight: str = ""


class DemandAnalysis(BaseModel):
    """Job demand analysis."""

    total_jobs: int = Field(default=0, ge=0)
    demand_level: Literal["Low", "Moderate", "High", "Very High", "Unknown"] = "Unknown"
    demand_insight: str = ""


class SkillsAnalysis(BaseModel):
    """Skills required in the job market."""

    technical_skills: list[str] = Field(default_factory=list)
    tools_and_platforms: list[str] = Field(default_factory=list)
    soft_skills: list[str] = Field(default_factory=list)
    emerging_skills: list[str] = Field(default_factory=list)
    skills_insight: str = ""


class TalentMarketReport(BaseModel):
    """Complete final talent market intelligence report."""

    job_title: str
    location: str
    experience_level: str

    demand: DemandAnalysis
    salary: SalaryAnalysis
    skills: SkillsAnalysis

    key_insights: list[str] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)

    confidence: Literal["Low", "Medium", "High"] = "Low"
    data_limitations: list[str] = Field(default_factory=list)
