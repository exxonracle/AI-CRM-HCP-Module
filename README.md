# AI CRM HCP Module

This project is a prototype of an AI-assisted CRM system designed to help sales representatives log and manage interactions with Healthcare Professionals (HCPs).

The system allows users to log interactions either through a structured form or through a conversational chat interface powered by an AI agent.

## Tech Stack

Frontend:
- React
- Redux Toolkit

Backend:
- Python
- FastAPI

AI Layer:
- LangGraph Agent with tool-based architecture

## Features

### Interaction Logging
Sales representatives can log interactions with doctors using a form including:
- Doctor name
- Hospital
- Notes

### Chat Assistant
Users can also interact with the system using commands such as:

```
log interaction
history
followup
material
```

The AI agent determines which tool should handle the request.

## Tools Implemented

The LangGraph agent uses the following tools:

1. Log Interaction Tool – stores a new interaction record
2. Edit Interaction Tool – modifies previously logged interactions
3. Follow‑up Suggestion Tool – suggests next actions for the sales representative
4. HCP History Tool – retrieves previous interactions with a doctor
5. Material Recommendation Tool – suggests product material for the doctor

## Running the Project

### Backend

```
cd backend
source venv/bin/activate
uvicorn main:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

API documentation:

```
http://127.0.0.1:8000/docs
```

### Frontend

```
cd frontend
npm start
```

Frontend runs at:

```
http://localhost:3000
```

## System Flow

1. User logs an interaction through the form or chat interface
2. React frontend sends a request to the FastAPI backend
3. FastAPI invokes the LangGraph agent
4. The agent decides which tool should process the request
5. The tool executes the logic and returns structured data
6. The response is displayed in the UI

## Notes

This project is a prototype built to demonstrate how an AI‑assisted CRM system could be structured. The focus is on showing the interaction between the frontend, backend, and AI agent rather than building a full production system.
