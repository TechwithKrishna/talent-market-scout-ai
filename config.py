
import os
from pathlib import Path

from dotenv import load_dotenv

# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# Load environment variables from .env
load_dotenv(BASE_DIR / ".env")

# Gemini configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# JobsForce configuration
JOBSFORCE_BASE_URL = "https://jobsforceindia.com/api/public/v1/jobs"


def validate_gemini_config():
    """Check whether Gemini API credentials are available."""
    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. Add it to your .env file."
        )


def get_project_info():
    """Return basic project configuration."""
    return {
        "project_name": "Talent Market Scout AI",
        "gemini_model": GEMINI_MODEL,
        "job_data_provider": "JobsForce India",
        "job_api_authentication": "Not required",
        "job_api_url": JOBSFORCE_BASE_URL,
    }
