
# Talent Market Scout AI

![Tests](https://img.shields.io/badge/Tests-14%2F14%20Passed-brightgreen)

### AI-Powered Talent Market Intelligence Agent

Talent Market Scout AI is an intelligent job-market research application that analyzes job listings to identify hiring demand, salary patterns, in-demand skills, and career opportunities.

Built using Python, LangGraph, Gemini AI, and the Adzuna Jobs API, the system combines deterministic data analysis with AI-powered market insights to generate structured talent market reports.

---

## Project Overview

The platform helps job seekers and talent researchers understand the employment market for a particular role and location.

Users provide a job title, location, and experience level. The system retrieves relevant job listings, analyzes available information, and generates an AI-powered report.

When essential information is missing, the agent pauses its workflow and requests clarification from the user.

## Key Features

- **Real Job Data:** Retrieve job listings through the Adzuna API.
- **AI-Powered Insights:** Use Gemini to generate market insights and career recommendations.
- **Human-in-the-Loop:** Request clarification when essential user information is missing.
- **Demand Analysis:** Analyze the volume of retrieved job listings.
- **Salary Analysis:** Calculate salary statistics when usable salary data is available.
- **Skills Intelligence:** Identify technical and soft skills mentioned in job descriptions.
- **Structured Reports:** Validate report outputs using Pydantic.
- **Interactive Dashboard:** Explore results through Streamlit.
- **Automated Testing:** Validate workflow, analysis, and deduplication logic using Pytest.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Agent workflow orchestration |
| LangChain | LLM integration |
| Gemini AI | Market insights and report generation |
| Adzuna API | Job listing retrieval |
| Pydantic | Data validation |
| Streamlit | Frontend dashboard |
| Pandas | Data processing |
| Pytest | Automated testing |


## Test Results

### Automated Testing Status

<badge-placeholder/>

All **14 automated test cases passed successfully** using Pytest.

| Test Module | Test Cases | Result |
|---|---:|---|
| `test_graph.py` | 4 | PASSED |
| `test_analysis.py` | 6 | PASSED |
| `test_deduplication.py` | 4 | PASSED |
| **Total** | **14** | **14/14 PASSED** |

### Test Execution

Command:

```bash
python -m pytest -v
```

**Final Result: 14 passed**

The test suite validates:

- LangGraph request validation and human-in-the-loop interruption.
- Job demand and salary analysis.
- Technical and soft skill extraction.
- Duplicate job listing removal.


## Architecture

The application follows a multi-stage agent workflow:

1. User submits a job-market request.
2. Request validation checks required information.
3. LangGraph requests clarification if necessary.
4. Adzuna retrieves relevant job listings.
5. Python performs market analysis.
6. Gemini generates structured market insights.
7. Pydantic validates the report.
8. Streamlit displays the results.

See [Architecture Documentation](docs/architecture.md) for more details.

## Project Structure

```text
talent-market-scout-ai/
│
├── app.py
├── main.py
├── graph.py
├── state.py
├── nodes.py
├── tools.py
├── schemas.py
├── analysis.py
├── prompts.py
├── config.py
├── requirements.txt
├── .env.example
├── README.md
│
├── samples/
│   ├── clear_request.json
│   ├── clear_request.md
│   ├── ambiguous_request.json
│   └── ambiguous_request.md
│
├── docs/
│   └── architecture.md
│
└── tests/
    ├── test_graph.py
    ├── test_analysis.py
    └── test_deduplication.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/talent-market-scout-ai.git
cd talent-market-scout-ai
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Add your API credentials:

```dotenv
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash

ADZUNA_APP_ID=your_adzuna_app_id
ADZUNA_APP_KEY=your_adzuna_app_key

ADZUNA_COUNTRY=in
```

Never commit your actual `.env` file to GitHub.

## API Configuration

### Gemini API

Obtain a Gemini API key through Google AI Studio:

https://aistudio.google.com/

### Adzuna API

Register for developer access and obtain your application ID and key:

https://developer.adzuna.com/

API availability and supported country coverage should be verified before running live searches.

## Running the Application

Launch the Streamlit dashboard:

```bash
streamlit run app.py
```

The application will open in your browser.

## Running Tests

Run all automated tests:

```bash
python -m pytest -v
```

Run individual test modules:

```bash
python -m pytest tests/test_graph.py -v
python -m pytest tests/test_analysis.py -v
python -m pytest tests/test_deduplication.py -v
```

## Sample Use Cases

### Use Case 1: Clear Request

Input:

- Job Title: Data Scientist
- Location: Delhi, India
- Experience Level: Entry Level

Expected behavior:

The agent validates the request, retrieves job listings, performs market analysis, and generates a structured report.

### Use Case 2: Ambiguous Request

Input:

"Analyze the technology job market."

Expected behavior:

The agent identifies missing information, pauses for clarification, receives user input, and resumes the workflow.

See the `samples/` directory for example requests.

## Output Report

The structured market report includes:

- Job market demand
- Salary statistics
- Technical skills
- Tools and platforms
- Soft skills
- Market insights
- Career recommendations
- Confidence level
- Data limitations

## Important Data Limitations

- Retrieved job listings represent an API result sample, not the entire job market.
- Salary data may be missing or inconsistent.
- Salary comparisons require compatible currencies and pay periods.
- Keyword-based skill extraction may not capture context.
- AI-generated recommendations depend on the quality and coverage of retrieved data.

## Future Enhancements

- Integration with multiple job portals.
- NLP-based skill extraction.
- Salary normalization by currency and pay period.
- Historical hiring trend analysis.
- Employer-level talent intelligence.
- Advanced market comparison dashboards.
- Persistent workflow storage.

## License

This project is developed for educational, research, and demonstration purposes.

---

**Talent Market Scout AI — Turning Job Market Data into Actionable Talent Intelligence.**
