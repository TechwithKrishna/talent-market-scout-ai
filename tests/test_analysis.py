
from schemas import JobResult
from analysis import (
    analyze_demand,
    analyze_salary,
    analyze_skills,
    extract_skills,
)


def create_sample_jobs():
    """Create sample job listings for testing."""

    return [
        JobResult(
            job_title="Data Scientist",
            company="Company A",
            location="Delhi",
            description=(
                "Python, SQL, Machine Learning, "
                "Pandas, communication and problem solving."
            ),
            salary_min=500000,
            salary_max=800000,
        ),
        JobResult(
            job_title="Data Analyst",
            company="Company B",
            location="Delhi",
            description=(
                "Python, SQL, Excel, Power BI, "
                "teamwork and analytical thinking."
            ),
            salary_min=400000,
            salary_max=600000,
        ),
        JobResult(
            job_title="ML Engineer",
            company="Company C",
            location="Noida",
            description=(
                "Python, Deep Learning, TensorFlow, "
                "Docker and communication."
            ),
            salary_min=600000,
            salary_max=1000000,
        ),
    ]


def test_analyze_demand():
    """Verify job listing volume analysis."""

    jobs = create_sample_jobs()

    result = analyze_demand(jobs)

    assert result.total_jobs == 3
    assert result.demand_level == "Low"


def test_analyze_demand_with_no_jobs():
    """Verify behavior when no jobs are available."""

    result = analyze_demand([])

    assert result.total_jobs == 0
    assert result.demand_level == "Unknown"


def test_analyze_salary():
    """Verify salary statistics."""

    jobs = create_sample_jobs()

    result = analyze_salary(jobs)

    assert result.jobs_with_salary == 3
    assert result.minimum_salary == 500000
    assert result.maximum_salary == 800000
    assert result.average_salary is not None


def test_analyze_salary_without_data():
    """Verify salary analysis when salary data is missing."""

    jobs = [
        JobResult(
            job_title="Data Analyst",
            company="Company A",
            location="Delhi",
            description="Python and SQL",
        )
    ]

    result = analyze_salary(jobs)

    assert result.jobs_with_salary == 0
    assert result.average_salary is None


def test_extract_skills():
    """Verify technical and soft skill extraction."""

    jobs = create_sample_jobs()

    result = extract_skills(jobs)

    technical_skills = [
        skill for skill, count in result["technical_skills"]
    ]

    soft_skills = [
        skill for skill, count in result["soft_skills"]
    ]

    assert "python" in technical_skills
    assert "sql" in technical_skills
    assert "communication" in soft_skills


def test_analyze_skills():
    """Verify structured skills analysis."""

    jobs = create_sample_jobs()

    result = analyze_skills(jobs)

    assert "python" in result.technical_skills
    assert isinstance(result.soft_skills, list)
