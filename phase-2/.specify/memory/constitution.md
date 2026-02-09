<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.1.0 (MINOR: Added 5 core principles specific to Todo App Phase II)
Modified principles:
- PRINCIPLE_1_NAME → I. Spec-Kit Plus + Claude Code Only (NON-NEGOTIABLE)
- PRINCIPLE_2_NAME → II. Clear Frontend/Backend Separation
- PRINCIPLE_3_NAME → III. JWT-Based Authentication (Stateless Backend)
- PRINCIPLE_4_NAME → IV. Strict User Data Isolation
- PRINCIPLE_5_NAME → V. Incremental, Verifiable Specifications
- PRINCIPLE_6_NAME → VI. Full-Stack Integration Focus
Added sections:
- SECTION_2_NAME → Technology Stack Requirements
- SECTION_3_NAME → Development Workflow and Scope
Removed sections:
- None
Templates requiring updates:
- ✅ plan-template.md: Contains "Constitution Check" that will reference new principles
- ✅ spec-template.md: Scope/requirements alignment with new principles
- ✅ tasks-template.md: Task categorization reflects new principle-driven task types
- ⚠️ No command files found to update
- ⚠️ No README file found to update
Follow-up TODOs: None
-->
# Todo App Phase II — Authenticated Full-Stack Web Application Constitution

## Core Principles

### I. Spec-Kit Plus + Claude Code Only (NON-NEGOTIABLE)
All development must use Spec-Kit Plus methodology with Claude Code assistance only; No manual coding outside of spec-driven development; Ensures reproducible, verifiable system with consistent development approach

### II. Clear Frontend/Backend Separation
Frontend and backend code must be strictly separated; Frontend: Next.js (App Router) handles UI presentation; Backend: FastAPI handles business logic and data persistence; Communication occurs only through well-defined API contracts

### III. JWT-Based Authentication (Stateless Backend)
Authentication must use Better Auth with JWT tokens; Backend remains stateless with no server-side session storage; Token validation follows industry security standards; User identity verified on every authenticated request

### IV. Strict User Data Isolation
Users can only access their own data; Database queries must always include user ownership filters; Cross-user data access is prohibited; Authorization checks applied at API layer for all protected resources

### V. Incremental, Verifiable Specifications
Features developed through incremental, testable specifications; Each feature must have clear acceptance criteria; Changes must be verifiable against spec requirements; Maintains system integrity and predictability

### VI. Full-Stack Integration Focus
End-to-end functionality spanning frontend and backend must work seamlessly; User flows tested across the entire technology stack; Integration points validated between all system components

## Technology Stack Requirements
Next.js (App Router) for frontend; FastAPI for backend; Better Auth for authentication; SQLModel for ORM; Neon Serverless PostgreSQL for database; All components must work in integrated fashion

## Development Workflow and Scope
Focus on user signup & login, auth-protected CRUD for todos, user-owned task isolation; Out of scope: AI features, deployment/devops, advanced task features; All features must follow spec-driven development approach with clear acceptance criteria

## Governance
Spec-driven development governs all changes; All features must follow the defined tech stack; Changes to core architecture require explicit approval; Compliance with security and data isolation requirements is mandatory

**Version**: 1.1.0 | **Ratified**: 2026-01-19 | **Last Amended**: 2026-01-19