
# Sample 2: Ambiguous Job Market Request

## Initial User Request

"Analyze the job market for entry-level technology professionals."

## Initial Input

| Parameter | Value |
|---|---|
| Job Title | Missing |
| Location | Missing |
| Experience Level | Entry Level |
| Clarification Required | Yes |

## Agent Behavior

The agent detects that the job title and location are missing.

It pauses the workflow using LangGraph's `interrupt()` function.

## Clarification Question

"Please specify your job title and location so I can search relevant jobs."

## User's Clarification

| Parameter | Value |
|---|---|
| Job Title | Data Analyst |
| Location | Delhi, India |
| Experience Level | Entry Level |

## Expected Workflow

1. Receive the initial request.
2. Validate the required information.
3. Identify missing fields.
4. Pause execution using human-in-the-loop functionality.
5. Ask the user for clarification.
6. Resume execution using `Command(resume=...)`.
7. Retrieve relevant job listings.
8. Analyze market demand, salary information, and skills.
9. Generate the final structured report.

## Expected Outcome

The system should successfully resume the interrupted workflow after receiving valid clarification.

It should not restart the entire workflow or lose the original conversation state.

## Key Feature Demonstrated

**Human-in-the-Loop (HITL)**

The agent requests human input whenever essential information is missing, improving the relevance and accuracy of its analysis.
