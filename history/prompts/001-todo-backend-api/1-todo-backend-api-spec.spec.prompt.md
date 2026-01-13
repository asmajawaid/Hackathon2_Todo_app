---
id: 1
title: todo-backend-api-spec
stage: spec
date: 2026-01-12
surface: agent
model: claude-opus-4-5-20251101
feature: todo-backend-api
branch: 001-todo-backend-api
user: Claude Code User
command: "/sp.specify"
labels: [specification, backend, api, todo, jwt, authentication]
links:
  spec: specs/001-todo-backend-api/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-backend-api/spec.md
 - specs/001-todo-backend-api/checklists/requirements.md
tests:
 - specs/001-todo-backend-api/checklists/requirements.md
---

## Prompt

# Phase II – Todo Full-Stack Backend Specification

## Context
Frontend for the Todo application is already implemented using **Next.js 16 App Router**.
Now we need to design and implement the **backend service** using a **spec-driven, agentic workflow**.

The backend will be a **FastAPI REST service** with:
- Persistent storage
- JWT-based authentication
- User-scoped task isolation
- Clean API design for frontend integration

Manual coding is NOT allowed. All implementation must be agent-generated via Claude Code + Spec-Kit Plus.

---

## Objective
Build a secure, scalable backend that supports **Basic Level Todo features** for authenticated users.

---

## Functional Requirements (Backend)

### Task Management (Per Authenticated User)
- Create task
- View all tasks
- View single task
- Update task
- Delete task
- Mark task as complete / incomplete

Each task MUST belong to exactly one authenticated user.

---

## Authentication & Security
- Authentication handled on frontend using **Better Auth**
- Backend must NOT manage sessions
- Backend must:
  - Accept JWT tokens issued by Better Auth
  - Verify JWT using shared secret
  - Extract user_id from token
  - Reject unauthorized requests
  - Ensure URL user_id matches token user_id

---

## API Endpoints

| Method | Endpoint | Description |
|------|---------|-------------|
| GET | `/api/{user_id}/tasks` | List all user tasks |
| POST | `/api/{user_id}/tasks` | Create task |
| GET | `/api/{user_id}/tasks/{id}` | Get task |
| PUT | `/api/{user_id}/tasks/{id}` | Update task |
| DELETE | `/api/{user_id}/tasks/{id}` | Delete task |
| PATCH | `/api/{user_id}/tasks/{id}/complete` | Toggle completion |

---

## Data Model

### Task
- id (UUID, primary key)
- title (string, required)
- description (string, optional)
- completed (boolean)
- user_id (string, from JWT)
- created_at (timestamp)
- updated_at (timestamp)

---

## Technology Stack

- Backend: **Python FastAPI**
- ORM: **SQLModel**
- Database: **Neon Serverless PostgreSQL**
- Auth: **Better Auth (JWT verification only)**
- Spec Driven: **Claude Code + Spec-Kit Plus**

---

## Non-Functional Requirements
- RESTful design
- Secure JWT verification middleware
- Clean separation of concerns
- Production-ready structure
- Easy frontend consumption

---

## Deliverables
1. Backend architecture plan
2. Database schema
3. JWT verification middleware
4. API route definitions
5. Integration instructions for frontend
6. Agent task breakdown

---

## Skills to Use
- spec-driven-analysis
- REST API Design (FastAPI)
- Database Modeling (SQLModel + Neon)
- Authentication & JWT Flow
- Agentic Dev Workflow
- Frontend Integration (Next.js App Router)

---

## Agents to Use
- requirement-validator
- spec-validator-phase2
- backend-architect-phase2
- auth-security-agent
- data-persistence-agent
- frontend-architect-p2
- integration-orchestrator

## Response snapshot

Specification created for the Todo Backend API feature. The specification includes:

- User scenarios for creating, viewing, updating, and deleting tasks
- Functional requirements for JWT authentication, task management, and data isolation
- Key entities (Task and User)
- Success criteria with measurable outcomes

The specification covers all the requirements from the original feature description, including JWT-based authentication, user-scoped task isolation, and persistent storage using Neon Serverless PostgreSQL.

## Outcome

- ✅ Impact: Created comprehensive specification for Todo Backend API with authentication and user isolation
- 🧪 Tests: Created specification quality checklist that validates all requirements
- 📁 Files: Created spec.md and requirements checklist in specs/001-todo-backend-api/
- 🔁 Next prompts: Ready for clarification with /sp.clarify or planning with /sp.plan
- 🧠 Reflection: Specification follows template structure and captures all essential elements from feature description

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - All checklist items validated
- Prompt variant (if applicable): Standard specification creation
- Next experiment (smallest change to try): Proceed to planning phase