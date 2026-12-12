
# Talent Market Scout AI
## System Architecture and Technical Documentation

## 1. Project Overview

Talent Market Scout AI is an AI-powered talent market intelligence system that analyzes real job listings to identify hiring demand, salary patterns, required skills, and market insights.

The system combines deterministic Python-based analysis with Gemini-powered reasoning to generate structured talent market reports.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| LangGraph | Agent workflow orchestration |
| LangChain | LLM integration |
| Gemini AI | Intelligent market report generation |
| Adzuna API | Real-world job listing retrieval |
| Pydantic | Structured data validation |
| Streamlit | Interactive user interface |
| Pandas | Job data processing |
| Pytest | Automated testing |

## 3. High-Level Architecture

```text
                  USER
                   |
                   v
          STREAMLIT FRONTEND
                   |
                   v
          USER REQUEST VALIDATION
                   |
             Missing Data?
              /       \
            Yes        No
             |          |
             v          |
       HUMAN INPUT      |
        (HITL)          |
             |          |
             v          v
          LANGGRAPH WORKFLOW
                   |
                   v
            ADZUNA JOB API
                   |
                   v
          JOB DATA COLLECTION
                   |
                   v
          DATA PROCESSING
                   |
                   v
          MARKET ANALYSIS
             /    |    \
            /     |     \
        DEMAND  SALARY  SKILLS
            \     |     /
             \    |    /
                   |
                   v
               GEMINI AI
                   |
                   v
          STRUCTURED REPORT
                   |
                   v
          STREAMLIT DASHBOARD
```

## 4. LangGraph Workflow

The application uses a StateGraph workflow.

### Node 1: Validate Request

Function: `validate_request_node`

Responsibilities:
- Receive user requirements.
- Check whether job title is provided.
- Check whether location is provided.
- Identify missing information.

### Node 2: Clarification

Function: `clarify_request_node`

Responsibilities:
- Pause workflow when required information is missing.
- Ask the user for clarification.
- Resume workflow after receiving valid input.

Technology:
- LangGraph `interrupt()`
- LangGraph `Command(resume=...)`

### Node 3: Search Jobs

Function: `search_jobs_node`

Responsibilities:
- Call the Adzuna Jobs API.
- Retrieve relevant job listings.
- Extract job title, company, location, description, and available salary information.

### Node 4: Analyze Market

Function: `analyze_market_node`

Responsibilities:
- Process retrieved job listings.
- Calculate salary statistics when valid data is available.
- Identify frequently mentioned skills.
- Summarize observed listing volume.

### Node 5: Generate Report

Function: `generate_report_node`

Responsibilities:
- Send market data to Gemini.
- Generate market insights.
- Produce career recommendations.
- Validate the report using Pydantic structured output.

## 5. Data Flow

1. User submits a job-market request through Streamlit.
2. The request enters the LangGraph workflow.
3. The validation node checks required information.
4. If information is missing, the workflow pauses for human clarification.
5. The Adzuna API retrieves relevant job listings.
6. Python processes and analyzes the retrieved data.
7. Gemini generates an intelligent market report.
8. Pydantic validates the report structure.
9. Streamlit displays the final results.

## 6. Human-in-the-Loop Architecture

Human-in-the-loop functionality improves the quality of user requests.

Example:

Initial request:

"Analyze the technology job market."

Missing information:
- Job title
- Location

Agent response:

"Please specify your job title and location."

User clarification:

- Job title: Data Analyst
- Location: Delhi, India

The workflow resumes from its interruption point rather than starting a new workflow.

## 7. Market Analysis Components

### Job Demand Analysis

Measures the number of job listings retrieved.

Important limitation: Retrieved listing volume is a sample, not a complete measure of total market demand.

### Salary Analysis

Calculates:
- Average salary
- Median salary
- Minimum salary
- Maximum salary
- Number of listings with salary information

Salary figures must only be compared when currency and pay periods are compatible.

### Skills Analysis

Identifies:
- Technical skills
- Tools and platforms
- Soft skills
- Emerging skills where supported by evidence

Skills are extracted from job descriptions using keyword-based analysis.

## 8. Gemini Integration

Gemini is used for:
- Market insight generation
- Interpreting job-market patterns
- Career recommendations
- Structured report generation

Deterministic Python calculations provide the underlying statistics.

Gemini should not invent missing salary figures, job counts, or skills evidence.

## 9. Error Handling

The application handles:
- Missing API credentials
- API request failures
- Network timeouts
- Invalid API responses
- LLM generation errors
- Invalid structured output

Errors are returned to the application for display.

## 10. Expected Output

The final report contains:

- Job title
- Location
- Experience level
- Job demand analysis
- Salary analysis
- Technical and soft skills
- Key market insights
- Career recommendations
- Confidence level
- Data limitations

## 11. Project Limitations

- Job listings depend on external API availability.
- Retrieved results may not represent the entire job market.
- Salary information may be missing or inconsistent.
- Keyword-based skill extraction may miss context.
- AI-generated insights require evidence-based validation.

## 12. Future Enhancements

- Multi-source job data integration.
- Advanced skill extraction using NLP.
- Salary normalization by currency and pay period.
- Historical job-market trend analysis.
- Employer-level hiring intelligence.
- Interactive market comparison dashboard.
- Persistent workflow storage.
