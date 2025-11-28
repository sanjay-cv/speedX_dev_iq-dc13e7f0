# SalesIQ

SalesIQ is an agentic, ontology-driven AI platform to automate and modernize enterprise sales workflows. It automates lead capture, qualification, customer outreach, proposal drafting, compliance checks, and CRM updates, all governed by robust human-in-the-loop controls.

## Features
- Automated lead intake and qualification
- Proposal generation with compliance checks
- Exception and incident management
- Human-in-the-loop review and override
- CRM integration
- Multi-tenant, RBAC-secured

## Tech Stack
- **Backend:** FastAPI (Python), Neo4j (via psycopg2 for Postgres fallback), JWT Auth
- **Frontend:** Next.js (React, TypeScript)
- **Database:** Neo4j (primary), Postgres (for user/auth)
- **Testing:** pytest (backend), Jest/React Testing Library (frontend)

## Getting Started

### Backend
1. `cd backend`
2. `python -m venv venv && source venv/bin/activate`
3. `pip install -r requirements.txt`
4. Set environment variables (see `.env.example`)
5. `uvicorn app.main:app --reload`

### Frontend
1. `cd frontend`
2. `npm install`
3. `npm run dev`

### Testing
- Backend: `pytest`
- Frontend: `npm run test`

## Folder Structure
- `backend/` — FastAPI app, agents, db, tests
- `frontend/` — Next.js app, components, pages, hooks

## Environment Variables
See `.env.example` in backend and frontend for required variables (Neo4j URI, JWT secret, etc).

## License
MIT
