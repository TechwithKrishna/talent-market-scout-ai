# Talent Market Scout AI
### Architecture, Human-in-the-Loop, Failure Modes & Future Scope

## 1. Architecture

Talent Market Scout AI is an AI-powered talent market intelligence agent that analyzes job listings to generate structured insights about job demand, salary trends, and in-demand skills.

The application uses Python, LangGraph, Google Gemini (`gemini-2.5-flash`), Pydantic, and Streamlit. JobsForce India provides the job listing data.

The workflow is implemented using a LangGraph StateGraph with a typed state schema. The state maintains the user query, search parameters, retrieved job listings, analysis results, clarification information, and generated market brief.

The workflow separates job retrieval, market analysis, and report generation into distinct stages. Pydantic models validate the structured output, which is presented in JSON and Markdown formats.

## 2. Human-in-the-Loop

The agent supports clarification when a user's search request is ambiguous or missing important information.

LangGraph's `interrupt()` pauses execution and requests additional information from the user. The workflow resumes using `Command(resume=...)` with a checkpointer (`MemorySaver`) and the same thread identifier.

This allows the agent to preserve its workflow state instead of restarting the entire process after clarification.

The Streamlit interface provides a way to interact with the agent and review its generated market analysis.

## 3. Failure Modes and Reliability

The system accounts for several potential failure scenarios:

- **Ambiguous requests:** The workflow requests clarification before proceeding.
- **Limited job data:** The report distinguishes retrieved listing volume from overall market demand.
- **Missing salary information:** Salary analysis uses available records and highlights unverified salary periods.
- **Incomplete descriptions:** Skill extraction reports only skills explicitly identified in available job descriptions.
- **Duplicate listings:** Job deduplication reduces repeated records.
- **API failures:** HTTP errors, connection failures, and invalid responses are handled with error reporting.
- **Low-confidence analysis:** The generated report communicates data limitations and confidence rather than presenting weak evidence as certainty.

The system prioritizes transparent, evidence-based reporting over unsupported conclusions.

## 4. What's Next?

Future improvements include expanding job-source coverage, retrieving complete job descriptions, improving job relevance and experience-level matching, normalizing salary periods, and adding stronger skill extraction.

Additional planned improvements include a search-plan approval stage, parallel analysis for larger datasets using LangGraph's Send API, retry and fallback model strategies, deployment, and long-term preference memory using LangGraph Store.

The overall goal is to develop a reliable, explainable, and extensible AI agent for talent market intelligence.

---

**Technology Stack:** Python | LangGraph | Google Gemini | Pydantic | Streamlit | JobsForce India API