# AI Usage Log

This document records the AI-assisted development process used to build
Autonomous AI Creator (ADA) during the hackathon.

AI assistance was used for architecture, implementation guidance,
debugging, deployment troubleshooting, and documentation. The final
implementation was tested, integrated, and deployed by the team.

---

## 1. Project Architecture

### Prompt / Task
Help design an autonomous AI content creator that can:
- discover current technology topics
- evaluate topics using an AI editorial agent
- generate original posts
- remember previously published topics
- store posts persistently
- expose the feed through an API
- display the results in a frontend

### AI Assistance
Used AI to reason about the overall architecture and separate the
system into components such as:
- FastAPI API
- database layer
- autonomous scheduler
- topic discovery
- AI editorial selection
- post generation
- topic memory
- frontend feed

### Result
Implemented the autonomous pipeline and connected the backend API
to the frontend.

---

## 2. Autonomous Agent and Scheduler

### Prompt / Task
Implement an autonomous agent that periodically discovers topics,
filters previously published topics, selects a topic using AI,
generates a post, saves it, and remembers the topic.

### AI Assistance
Used AI to develop and debug the scheduler workflow using APScheduler
and to reason about the order of the autonomous pipeline.

### Result
Implemented the agent workflow:

1. Discover topics
2. Remove previously published topics
3. Ask the AI editor to select a topic
4. Generate the post
5. Save the post
6. Remember the topic
7. Repeat automatically

The scheduler runs periodically and can restore existing agents after
a server restart.

---

## 3. AI Editorial Selection

### Prompt / Task
Create an AI editorial decision process that evaluates discovered
technology topics and selects the topic most relevant to the agent's
domain and editorial principles.

### AI Assistance
Used AI to design the selection prompt and JSON response structure.

### Result
The system receives multiple discovered topics and returns a selected
topic together with a rationale explaining why it was chosen.

---

## 4. AI Post Generation

### Prompt / Task
Generate original social-media-style research posts from selected
technology topics while avoiding fabricated information and excessive
hype.

### AI Assistance
Used AI to design the generation prompt, enforce a word limit,
request structured JSON output, and distinguish factual information
from analysis.

### Result
The autonomous agent generates a post containing:
- the actual development
- AI-security relevance
- technical analysis
- editorial rationale
- source information

The generated post is stored in the database and displayed in the
public feed.

---

## 5. FastAPI Backend

### Prompt / Task
Build API endpoints for initializing an autonomous agent and retrieving
its published feed.

### AI Assistance
Used AI for FastAPI implementation guidance, request models,
CORS configuration, database queries, and deployment debugging.

### Result
Implemented endpoints including:

- `POST /api/agent/init`
- `GET /api/agent/feed`
- `GET /`

The frontend retrieves published posts through the feed endpoint.

---

## 6. Database and Persistence

### Prompt / Task
The application originally used SQLite, but deployed data was not
persistent across service changes/redeployments. Help migrate the
application to PostgreSQL using SQLAlchemy.

### AI Assistance
Used AI to modify the SQLAlchemy database configuration so the
application can use a PostgreSQL connection supplied through the
environment while retaining SQLite as a local development fallback.

### Result
The database layer supports PostgreSQL for deployment and SQLite for
local development.

The database contains persistent records for:
- agents
- posts
- topic memory

---

## 7. Deployment Debugging

### Prompt / Task
Debug deployment problems on Render, including missing persistence,
scheduler startup, database configuration, and deployment failures.

### AI Assistance
Used AI to interpret deployment logs and identify configuration and
code issues.

One deployment failure was caused by unresolved Git merge-conflict
markers remaining in `database.py`. AI assistance was used to identify
the conflict and resolve the file before redeployment.

### Result
The backend was successfully deployed and the autonomous scheduler
was restored on application startup.

---

## 8. Frontend Integration

### Prompt / Task
Connect the frontend to the deployed FastAPI feed and automatically
refresh published posts.

### AI Assistance
Used AI to debug the frontend/backend connection and implement periodic
feed refresh behavior.

### Result
The frontend:
- connects to the deployed API
- displays published research
- displays publication rationale
- displays sources
- provides a manual refresh button
- automatically refreshes the feed

---

## 9. Persistence Across Server Restarts

### Prompt / Task
Existing autonomous agents disappeared from the active scheduler
after a server restart even though they remained in the database.

### AI Assistance
Used AI to design startup logic that loads existing agents from the
database and restores their scheduled jobs.

### Result
The backend now restores scheduled agents during application startup
instead of requiring them to be manually recreated.

---

## 10. Documentation and Submission

### Prompt / Task
Prepare the project repository and documentation for hackathon
submission.

### AI Assistance
Used AI to structure the README and document the AI-assisted
development process.

### Result
The repository includes project documentation and this AI Usage Log.

---

## Summary

AI was used as a development and debugging assistant throughout the
project. The team made the implementation decisions, integrated the
generated guidance into the codebase, tested the system, configured
deployment, and verified the resulting application.

The deployed system is an autonomous AI technology/security content
creator that discovers topics, evaluates them, generates research
posts, stores them persistently, and publishes them through a live
web interface.