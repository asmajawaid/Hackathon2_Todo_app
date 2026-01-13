<!--
Sync Impact Report:
Version change: 1.0.1 → 1.0.2
Modified principles: V (Technical Constraints), III (Test-First Development), IV (Minimal Viable Implementation), Project Structure Requirements
Added sections: Phase-specific requirements in multiple sections
Removed sections: None
Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->
# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All development must follow Spec-Driven Development methodology: specs are written and refined first, then code is generated from specs; No manual coding allowed - refine specs until Claude generates correct output; Implementation only occurs after spec approval.

### II. Agentic Development Stack
Use AI agents for all development tasks following the SDD workflow: Read constitution.md and speckit.specify → Create speckit.plan → Break down into speckit.tasks → Generate code for each task → Test each implementation → Update specs if issues found (NOT the code).

### III. Test-First Development (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced;
- **Phase 1**: All Python functions must include type hints and proper test coverage
- **Phase 2**: All components and API endpoints must have proper test coverage with Jest, React Testing Library, and E2E tests
- **Phase 3**: All AI services and automation features must have proper test coverage

### IV. Minimal Viable Implementation
Focus on the smallest viable change that meets requirements:
- **Phase 1**: In-memory storage only (Python lists/dictionaries), no external dependencies except pytest for testing, clean code principles with proper Python project structure
- **Phase 2**: Next.js App Router with minimal UI components, clean architecture with proper separation of concerns, reusable components following design system principles
- **Phase 3**: AI features integrated with minimal disruption to existing functionality, clean integration points with existing architecture

### V. Technical Constraints Compliance
All implementations must adhere to technical constraints:
- **Phase 1**: Python 3.12+ compatibility, UTF-8 encoding support, console menu interface with 1-6 options, Windows compatibility, use UV package manager for dependencies
- **Phase 2**: Next.js 14+ (App Router), TypeScript 5.x, React 18+, Tailwind CSS, FastAPI with Python 3.12+, SQLModel for database modeling, Neon PostgreSQL for persistent storage, Better Auth for authentication
- **Phase 3**: AI services integration, chat interface capabilities, automation engine compatibility

### VI. Progressive Evolution Architecture
Follow the phased approach: Phase 1 (Python 3.12 console app with 5 basic features), Phase 2 (Full-stack web app with Next.js + FastAPI + Neon), Phase 3 (AI Chatbot), Phase 4 (Kubernetes deployment), Phase 5 (Cloud deployment).

## Project Phases & Scope Boundaries

### Phase I – In-Memory Console Application
- Scope limited to a Python-based console Todo application.
- In-memory data only; no persistence guarantees.
- Focus on core domain logic and correctness.
- No web, no database, no AI, no deployment concerns.

### Phase II – Full-Stack Web Application
- Scope includes frontend, backend, and persistent storage.
- Technologies: Next.js (App Router), FastAPI, SQLModel, Neon DB.
- Phase I logic is treated as a reference, not rewritten.
- Authentication, authorization, and API contracts are introduced.
- No AI features or infrastructure automation in this phase.

### Phase III – AI-Powered Features
- Scope encompasses intelligent features and automation.
- Technologies: AI services, chat interfaces, automation engines.
- Built upon the stable foundation of Phase II.
- Advanced user experience with AI-driven insights and automation.
- No infrastructure automation or deployment pipeline changes in this phase.

## Enforcement Rules
- Each phase must be completed and validated before the next begins.
- Specs, plans, and tasks are phase-scoped.
- Violations of phase boundaries are blocking issues.

## Project Structure Requirements
Repository must maintain proper structure:
- **Phase 1**: `phase-1/` or `src/` for Python console app with in-memory storage
- **Phase 2**: `frontend/` for Next.js application, `backend/` for FastAPI application, `database/` for SQLModel definitions
- **Phase 3**: `ai-services/` for AI integration components

Deliverables include GitHub repo with Constitution file, specs history folder, README.md, CLAUDE.md; Proper project structure with type hints required for all functions.

## Development Workflow
Follow the established implementation workflow: Read constitution.md and speckit.specify → Create speckit.plan based on specifications → Break down into speckit.tasks → Generate code for each task → Test each implementation → Update specs if issues found (NOT the code); No manual coding allowed, refine specs until Claude generates correct output.

## Governance
This constitution supersedes all other development practices; Amendments require documentation, approval, and migration plan; All development must follow Spec-Driven Development principles as outlined; Complexity must be justified with clear value proposition; Use CLAUDE.md for runtime development guidance.

**Version**: 1.0.2 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-09
