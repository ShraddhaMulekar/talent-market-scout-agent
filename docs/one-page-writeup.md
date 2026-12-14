# Talent Market Scout Agent — Project Write-Up

## 1. Architecture

Talent Market Scout Agent is an AI-powered hiring market research application built using Python, LangGraph, LangChain, Gemini, FastAPI, and React.

The workflow starts by receiving a hiring request containing a job role, location, and optional experience. A typed `HiringState` manages information throughout the graph.

LangGraph coordinates the workflow through request validation, clarification, and market research nodes. The research pipeline integrates the Adzuna Jobs API to retrieve job postings, processes the collected data, and analyzes hiring demand, salaries, and required skills.

Pydantic models define the structured market report, which includes insights, confidence levels, recommendations, hiring outlook, and run notes.

The React frontend communicates with the FastAPI backend. The backend is deployed on Render and the frontend on Vercel.

## 2. Human-in-the-Loop

Human-in-the-loop functionality is implemented using LangGraph's `interrupt()` mechanism.

When the user submits a request without a required job role or location, the graph pauses and asks for the missing information.

`MemorySaver` is used as the checkpointer, and a thread ID identifies the workflow execution. The graph resumes using `Command(resume=answer)` after the user provides clarification.

This allows the agent to continue the same workflow instead of restarting the request.

## 3. Failure Modes and Handling

- **Incomplete requests:** The graph checks for missing job role or location and requests clarification.
- **Missing API credentials:** The Adzuna tool checks environment variables and raises an error if credentials are unavailable.
- **API and network failures:** The job search tool uses request timeouts, HTTP status validation, and exception handling.
- **Salary inconsistencies:** Salary validation handles missing, incomplete, invalid, and valid salary ranges.
- **Insufficient job results:** The research pipeline includes search broadening and retry logic to improve job coverage.
- **Data quality:** Job cleaning and duplicate removal help improve the quality of collected postings.

The current implementation uses an in-memory checkpointer, so workflow state is not guaranteed to survive a backend restart.

## 4. What's Next?

Future improvements include:

- Using persistent checkpoint storage for reliable workflow recovery.
- Improving job search pagination and data coverage.
- Adding stronger validation for user clarification responses.
- Expanding automated tests for edge cases and failure scenarios.
- Improving analysis evaluation and confidence calibration.
- Adding more detailed market visualizations and report exports.

## Technology Stack

Python | LangGraph | LangChain | Gemini | Adzuna API | FastAPI | React | Pydantic | Render | Vercel

**GitHub Repository:** https://github.com/ShraddhaMulekar/talent-market-scout-agent
**Live URL:** https://talent-market-scout-agent-ten.vercel.app/