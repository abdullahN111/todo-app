# Implementation Plan: REST CRUD API Implementation

**Branch**: `2-rest-crud-api` | **Date**: 2026-01-19 | **Spec**: [link](../spec.md)
**Input**: Feature specification from `/specs/2-rest-crud-api/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement REST API routes in FastAPI for all task operations using the existing SQLModel models. Create endpoints exactly as defined under `/api/{user_id}/tasks` with proper HTTP methods for task creation, retrieval, update, deletion, and completion toggle. Scope all database queries by `user_id` from the URL (no authentication enforcement) and add request/response validation using Pydantic/SQLModel schemas.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: FastAPI, SQLModel, Pydantic, uvicorn (using existing backend dependencies)
**Storage**: Neon Serverless PostgreSQL database (using existing backend database)
**Testing**: pytest for unit/integration tests (using existing backend test setup)
**Target Platform**: Linux server (containerizable)
**Project Type**: web - backend service with API endpoints
**Performance Goals**: API response times under 500ms, handle 1000 concurrent requests
**Constraints**: <200ms p95 response time for database operations, <100MB memory usage under normal load
**Scale/Scope**: Support up to 10,000 users with their associated tasks

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Spec-Kit Plus + Claude Code Only: Following spec-driven development approach
- ✅ Clear Frontend/Backend Separation: Backend implemented with FastAPI as API service
- ✅ JWT-Based Authentication: Will be implemented in future phase (currently trusting user_id from URL as specified)
- ✅ Strict User Data Isolation: All database queries will be scoped by user_id from URL to ensure data isolation
- ✅ Incremental, Verifiable Specifications: Following spec requirements step-by-step
- ✅ Full-Stack Integration Focus: Backend designed to integrate with frontend in future phases

## Project Structure

### Documentation (this feature)
```text
specs/2-rest-crud-api/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (existing backend structure)
```text
backend/
├── src/
│   ├── __init__.py
│   ├── main.py               # FastAPI app entry point (existing)
│   ├── config/
│   │   ├── __init__.py       # Existing
│   │   ├── settings.py       # Environment-driven settings (existing)
│   │   └── database.py       # SQLModel engine and session management (existing)
│   ├── models/
│   │   ├── __init__.py       # Existing
│   │   ├── user.py           # User SQLModel schema (existing)
│   │   └── task.py           # Task SQLModel schema (existing)
│   ├── api/
│   │   ├── __init__.py       # Existing
│   │   ├── deps.py           # Dependency injection (existing)
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── health.py     # Health check endpoint (existing)
│   │       └── tasks_v2.py   # NEW: REST API endpoints at /api/{user_id}/tasks
│   └── utils/
│       ├── __init__.py       # Existing
│       └── db_utils.py       # Database utilities (existing)
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_rest_api.py      # NEW: Tests for REST API endpoints
│   └── test_tasks_v2.py      # NEW: Additional task-specific tests
├── requirements.txt          # Existing
├── alembic/
│   └── env.py                # Database migration setup (existing)
└── Dockerfile                # Existing
```

**Structure Decision**: Building on the existing backend foundation by creating new routes in the tasks_v2.py file to implement the REST API endpoints at `/api/{user_id}/tasks` while maintaining the existing task routes. This allows for backward compatibility while implementing the new API structure as specified.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [None] | [N/A] | [N/A] |