---
id: 2
title: todo-backend-jwt-auth
stage: spec
date: 2026-01-12
surface: agent
model: claude-opus-4-5-20251101
feature: todo-backend-jwt
branch: 002-todo-backend-jwt
user: Claude Code User
command: "/sp.specify"
labels: [specification, backend, jwt, authentication, todo, fastapi]
links:
  spec: specs/002-todo-backend-jwt/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/002-todo-backend-jwt/spec.md
 - specs/002-todo-backend-jwt/checklists/requirements.md
tests:
 - specs/002-todo-backend-jwt/checklists/requirements.md
---

## Prompt

# Phase II – Todo Full-Stack Backend Specification (Revised)

## 1. Context
Frontend Todo application is already implemented using **Next.js 16 App Router** with **Better Auth** for authentication.

Backend will be a **FastAPI REST service** responsible for:
- Task CRUD operations
- JWT verification
- User-scoped data isolation
- Persistent storage in Neon PostgreSQL

All backend development must be **spec-driven and agent-generated** using Claude Code + Spec-Kit Plus.
Manual coding is not allowed.

---

## 2. Core Design Principles
- Authentication via JWT only (no sessions)
- `user_id` is extracted **ONLY from JWT**, never from URL
- REST-compliant API design
- Clear request/response schemas
- Deterministic error handling

---

## 3. Authentication & JWT Specification (DETAILED)

### Token Source
- JWT issued by **Better Auth** (Next.js frontend)

### JWT Standard
- Algorithm: **HS256**
- Library (Python): `python-jose`
- Secret: `JWT_SECRET` (shared with frontend)
- Token location: Authorization header as `Bearer {token}`

### JWT Claims Expected
- `user_id`: Unique identifier for the authenticated user
- `exp`: Expiration timestamp
- `iat`: Issued at timestamp
- `sub`: Subject (should match user_id)

### Verification Process
- Decode JWT using HS256 algorithm
- Verify signature using `JWT_SECRET`
- Check that `exp` is not in the past
- Extract `user_id` from claims for authorization

---

## 4. API Endpoints

### Authentication
All endpoints require JWT authentication in the Authorization header as `Bearer {token}`.

### Task Management Endpoints

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| GET | `/api/tasks` | List user's tasks | None | Array of Task objects |
| POST | `/api/tasks` | Create new task | Task object (title, description, completed) | Created Task object |
| GET | `/api/tasks/{id}` | Get specific task | None | Task object |
| PUT | `/api/tasks/{id}` | Update task | Task object (title, description, completed) | Updated Task object |
| DELETE | `/api/tasks/{id}` | Delete task | None | Empty response |
| PATCH | `/api/tasks/{id}/complete` | Toggle completion status | `{ "completed": true/false }` | Updated Task object |

---

## 5. Data Model

### Task Entity
- `id`: UUID (primary key, auto-generated)
- `title`: String (required, max 255 characters)
- `description`: String (optional, max 1000 characters)
- `completed`: Boolean (default: false)
- `user_id`: String (extracted from JWT, indexed)
- `created_at`: DateTime (auto-generated)
- `updated_at`: DateTime (auto-generated, updates on change)

### Database
- PostgreSQL (Neon Serverless)
- SQLModel ORM
- Indexes on `user_id` and `created_at`

---

## 6. Error Handling

### HTTP Status Codes
- `200`: Success (GET, PUT, PATCH)
- `201`: Created (POST)
- `204`: No Content (DELETE)
- `400`: Bad Request (invalid input)
- `401`: Unauthorized (invalid/expired JWT)
- `403`: Forbidden (user doesn't own the resource)
- `404`: Not Found (resource doesn't exist)
- `500`: Internal Server Error (unexpected errors)

### Error Response Format
```json
{
  "detail": "Human-readable error message",
  "error_code": "MACHINE_READABLE_ERROR_CODE"
}
```

---

## 7. Technology Stack

- Backend: Python FastAPI
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: JWT verification with python-jose
- Spec Driven: Claude Code + Spec-Kit Plus

---

## 8. Non-Functional Requirements
- RESTful design
- Secure JWT verification middleware
- Proper data validation
- Production-ready logging
- Clean separation of concerns

---

## 9. Deliverables
1. Complete FastAPI application
2. SQLModel database models
3. JWT authentication middleware
4. API route implementations
5. Error handling middleware
6. Comprehensive tests

## Response snapshot

Created a comprehensive specification for the Todo Backend JWT Authentication feature. The specification includes:

- User scenarios for creating, viewing, managing, and deleting tasks
- Detailed functional requirements for JWT authentication and task management
- Key entities (Task and User)
- Success criteria with measurable outcomes
- Proper validation of all requirements

The specification addresses all the requirements from the original feature description, with emphasis on JWT authentication, user-scoped task isolation, and proper API design.

## Outcome

- ✅ Impact: Created comprehensive specification for Todo Backend with JWT authentication
- 🧪 Tests: Created specification quality checklist that validates all requirements
- 📁 Files: Created spec.md and requirements checklist in specs/002-todo-backend-jwt/
- 🔁 Next prompts: Ready for clarification with /sp.clarify or planning with /sp.plan
- 🧠 Reflection: Specification follows template structure and captures all essential elements from feature description

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - All checklist items validated
- Prompt variant (if applicable): Standard specification creation
- Next experiment (smallest change to try): Proceed to planning phase