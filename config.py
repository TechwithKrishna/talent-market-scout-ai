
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

# Adzuna configuration
ADZUNA_APP_ID = os.getenv("ADZUNA_APP_ID", "")
ADZUNA_APP_KEY = os.getenv("ADZUNA_APP_KEY", "")
ADZUNA_COUNTRY = os.getenv("ADZUNA_COUNTRY", "in")


def validate_gemini_config():
    """Check whether Gemini API credentials are available."""
    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. Add it to your .env file."
        )


def validate_adzuna_config():
    """Check whether Adzuna API credentials are available."""
    if not ADZUNA_APP_ID or not ADZUNA_APP_KEY:
        raise ValueError(
            "Adzuna credentials are missing. "
            "Add ADZUNA_APP_ID and ADZUNA_APP_KEY to your .env file."
        )


def get_project_info():
    """Return basic project configuration."""
    return {
        "project_name": "Talent Market Scout AI",
        "gemini_model": GEMINI_MODEL,
        "adzuna_country": ADZUNA_COUNTRY,
    }
