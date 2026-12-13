
import re
from collections import Counter
from statistics import mean, median

from schemas import (
    JobResult,
    DemandAnalysis,
    SalaryAnalysis,
    SkillsAnalysis,
)


# Each canonical skill has alternative spellings and aliases.
# Skills are detected only when explicitly mentioned in job data.

SKILL_CATEGORIES = {
    "technical": {
        "python": ["python"],
        "sql": ["sql"],
        "machine learning": ["machine learning", "ml"],
        "deep learning": ["deep learning"],
        "R": ["r programming", "r language"],
        
        "Artificial Intelligence": [
            "artificial intelligence",
            "ai",
        ],
        "Natural Language Processing": [
            "natural language processing",
            "nlp",
        ],
        "Computer Vision": ["computer vision"],
        "Data Analysis": ["data analysis", "data analytics"],
        "Data Visualization": ["data visualization"],
        "Statistical Analysis": [
            "statistical analysis",
            "statistics",
        ],
        "Predictive Modeling": [
            "predictive modeling",
            "predictive modelling",
        ],
        "Data Mining": ["data mining"],
        "ETL": ["etl", "extract transform load"],
        "Big Data": ["big data"],
        "Generative AI": ["generative ai", "gen ai"],
        "Large Language Models": [
            "large language models",
            "large language model",
            "llm",
            "llms",
        ],
        "Prompt Engineering": ["prompt engineering"],
        "MLOps": ["mlops"],
        "Data Engineering": ["data engineering"],
    },

    "tools": {
        "Pandas": ["pandas"],
        "NumPy": ["numpy"],
        "Scikit-learn": [
            "scikit-learn",
            "scikit learn",
            "sklearn",
        ],
        "PyTorch": ["pytorch", "torch"],
        "TensorFlow": ["tensorflow"],
        "Keras": ["keras"],
        "OpenCV": ["opencv"],
        "Matplotlib": ["matplotlib"],
        "Seaborn": ["seaborn"],
        "Excel": ["excel", "microsoft excel"],
        "Power BI": ["power bi", "powerbi"],
        "Tableau": ["tableau"],
        "AWS": ["aws", "amazon web services"],
        "Microsoft Azure": ["azure", "microsoft azure"],
        "Google Cloud": ["google cloud", "gcp"],
        "Docker": ["docker"],
        "Kubernetes": ["kubernetes"],
        "Apache Spark": ["apache spark", "spark"],
        "Hadoop": ["hadoop"],
        "PostgreSQL": ["postgresql", "postgres"],
        "MySQL": ["mysql"],
        "MongoDB": ["mongodb", "mongo db"],
        "FastAPI": ["fastapi", "fast api"],
        "Streamlit": ["streamlit"],
        "LangChain": ["langchain"],
        "LangGraph": ["langgraph"],
        "Git": ["git", "github"],
        "Jupyter": ["jupyter", "jupyter notebook"],
        "PowerPoint": ["powerpoint", "power point"],
    },

    "emerging": {
        "Retrieval-Augmented Generation": [
            "retrieval augmented generation",
            "rag",
        ],
        "AI Agents": ["ai agents", "agentic ai", "ai agent"],
        "Vector Databases": [
            "vector database",
            "vector databases",
            "vector db",
        ],
        "Fine-Tuning": ["fine tuning", "fine-tuning"],
        "Hugging Face": ["hugging face"],
        "LLM Evaluation": [
            "llm evaluation",
            "model evaluation",
        ],
    },
}


SOFT_SKILLS = {
    "communication": [
        "communication",
        "communication skills",
        "verbal communication",
        "written communication",
    ],
    "problem solving": [
        "problem solving",
        "problem-solving",
        "analytical problem solving",
    ],
    "teamwork": [
        "teamwork",
        "team player",
        "working in a team",
    ],
    "leadership": [
        "leadership",
        "team leadership",
        "lead a team",
    ],
    "analytical thinking": [
        "analytical thinking",
        "analytical skills",
        "analytical mindset",
    ],
    "critical thinking": ["critical thinking"],
    "collaboration": [
        "collaboration",
        "collaborative",
        "cross-functional collaboration",
    ],
    "adaptability": [
        "adaptability",
        "adaptable",
        "flexibility",
    ],
    "time management": ["time management"],
    "attention to detail": [
        "attention to detail",
        "detail oriented",
        "detail-oriented",
    ],
    "creativity": ["creativity", "creative thinking"],
    "decision making": ["decision making", "decision-making"],
    "project management": ["project management"],
    "interpersonal skills": ["interpersonal skills"],
    "presentation skills": ["presentation skills"],
    "research skills": ["research skills"],
}


def normalize_text(text: str) -> str:
    """
    Normalize text so different spellings and punctuation
    can be matched consistently.
    """

    text = str(text).lower()

    # Treat hyphens, slashes and underscores as spaces.
    text = re.sub(r"[-/_]+", " ", text)

    # Preserve letters, numbers and common programming symbols.
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)

    # Normalize repeated whitespace.
    return re.sub(r"\s+", " ", text).strip()


def contains_skill(text: str, aliases: list[str]) -> bool:
    """Check whether any skill alias appears as a whole phrase."""

    for alias in aliases:
        normalized_alias = normalize_text(alias)

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(normalized_alias)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, text):
            return True

    return False


def count_skills_by_jobs(
    jobs: list[JobResult],
    skill_dictionary: dict,
) -> Counter:
    """
    Count how many distinct job descriptions mention each skill.

    A skill is counted at most once per job, regardless of
    how many times it appears in that description.
    """

    counts = Counter()

    for job in jobs:
        description = normalize_text(
            f"{job.job_title or ''} {job.description or ''}"
        )

        for skill, aliases in skill_dictionary.items():
            if contains_skill(description, aliases):
                counts[skill] += 1

    return counts


def extract_skills(jobs: list[JobResult]) -> dict:
    """Extract and rank skills from retrieved job listings."""

    technical_counts = count_skills_by_jobs(
        jobs,
        SKILL_CATEGORIES["technical"],
    )

    tools_counts = count_skills_by_jobs(
        jobs,
        SKILL_CATEGORIES["tools"],
    )

    emerging_counts = count_skills_by_jobs(
        jobs,
        SKILL_CATEGORIES["emerging"],
    )

    soft_counts = count_skills_by_jobs(
        jobs,
        SOFT_SKILLS,
    )

    return {
        "technical_skills": technical_counts.most_common(10),
        "tools_and_platforms": tools_counts.most_common(10),
        "emerging_skills": emerging_counts.most_common(10),
        "soft_skills": soft_counts.most_common(10),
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

    Salary periods must be verified before comparing values.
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
        skill
        for skill, count in extracted["technical_skills"]
    ]

    tools = [
        skill
        for skill, count in extracted["tools_and_platforms"]
    ]

    soft = [
        skill
        for skill, count in extracted["soft_skills"]
    ]

    emerging = [
        skill
        for skill, count in extracted["emerging_skills"]
    ]

    return SkillsAnalysis(
        technical_skills=technical,
        tools_and_platforms=tools,
        soft_skills=soft,
        emerging_skills=emerging,
        skills_insight=(
            "Skills are ranked by the number of distinct job "
            "descriptions mentioning each skill. Each skill is "
            "counted at most once per listing. Detection is "
            "keyword-based and depends on the available descriptions."
        ),
    )


def run_market_analysis(jobs: list[JobResult]) -> dict:
    """Run all deterministic market analysis functions."""

    return {
        "demand": analyze_demand(jobs).model_dump(),
        "salary": analyze_salary(jobs).model_dump(),
        "skills": analyze_skills(jobs).model_dump(),
    }
