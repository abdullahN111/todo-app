---
description: "Task list for backend foundation implementation"
---

# Tasks: Backend Foundation (FastAPI + SQLModel + Neon)

**Input**: Design documents from `/specs/1-backend-foundation/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification did not explicitly request test tasks, but considering the importance of reliability for a foundation component, we'll include contract and integration tests.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create backend project structure per implementation plan
- [X] T002 Initialize Python project with FastAPI, SQLModel, asyncpg, uvicorn dependencies in backend/requirements.txt
- [X] T003 [P] Create __init__.py files in all directories: backend/src/__init__.py, backend/src/config/__init__.py, backend/src/models/__init__.py, backend/src/api/__init__.py, backend/src/api/routes/__init__.py, backend/src/utils/__init__.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Setup database schema and connection management in backend/src/config/database.py
- [X] T005 Setup environment configuration management in backend/src/config/settings.py
- [X] T006 [P] Setup API routing structure in backend/src/main.py
- [X] T007 [P] Create base models/entities that all stories depend on in backend/src/models/user.py and backend/src/models/task.py
- [X] T008 Setup dependency injection framework in backend/src/api/deps.py
- [X] T009 Create database utilities in backend/src/utils/db_utils.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Backend API Service Setup (Priority: P1) 🎯 MVP

**Goal**: FastAPI service that connects to Neon PostgreSQL database and provides health check endpoint

**Independent Test**: The service can be started successfully and connects to the Neon database. Developers can make basic API calls to verify the connection and that the ORM is functioning properly.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Contract test for health endpoint in backend/tests/test_health.py
- [X] T011 [P] [US1] Integration test for database connection in backend/tests/test_database_connection.py

### Implementation for User Story 1

- [X] T012 [US1] Implement health check endpoint in backend/src/api/routes/health.py
- [X] T013 [US1] Initialize database connection in backend/src/config/database.py
- [X] T014 [US1] Add health check router to main application in backend/src/main.py
- [X] T015 [US1] Add startup event handler to initialize database in backend/src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Core Data Models Definition (Priority: P2)

**Goal**: SQLModel data models for users and tasks with proper relationships and validation

**Independent Test**: The models can be created in the database schema, and basic create/read/update/delete operations work correctly with the models.

### Tests for User Story 2 ⚠️

- [X] T016 [P] [US2] Contract test for user model in backend/tests/test_user_model.py
- [X] T017 [P] [US2] Contract test for task model in backend/tests/test_task_model.py

### Implementation for User Story 2

- [X] T018 [P] [US2] Implement User SQLModel schema in backend/src/models/user.py
- [X] T019 [P] [US2] Implement Task SQLModel schema in backend/src/models/task.py
- [X] T020 [US2] Define relationships between User and Task models
- [X] T021 [US2] Add validation rules to User and Task models according to data-model.md
- [X] T022 [US2] Create database initialization function to create tables in backend/src/config/database.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Unsecured Task Operations API (Priority: P3)

**Goal**: API endpoints for basic task operations (create, read, update, delete) without authentication

**Independent Test**: Basic task creation, retrieval, updating, and deletion operations can be performed through API endpoints without authentication.

### Tests for User Story 3 ⚠️

- [X] T023 [P] [US3] Contract test for POST /tasks endpoint in backend/tests/test_create_task.py
- [X] T024 [P] [US3] Contract test for GET /tasks/{task_id} endpoint in backend/tests/test_get_task.py
- [X] T025 [P] [US3] Contract test for GET /tasks endpoint in backend/tests/test_get_tasks.py
- [X] T026 [P] [US3] Contract test for PUT /tasks/{task_id} endpoint in backend/tests/test_update_task.py
- [X] T027 [P] [US3] Contract test for DELETE /tasks/{task_id} endpoint in backend/tests/test_delete_task.py

### Implementation for User Story 3

- [X] T028 [US3] Implement Task CRUD service in backend/src/api/routes/tasks.py
- [X] T029 [US3] Implement POST /tasks endpoint for task creation
- [X] T030 [US3] Implement GET /tasks/{task_id} endpoint for retrieving specific task
- [X] T031 [US3] Implement GET /tasks endpoint for retrieving user's tasks
- [X] T032 [US3] Implement PUT /tasks/{task_id} endpoint for updating tasks
- [X] T033 [US3] Implement DELETE /tasks/{task_id} endpoint for deleting tasks
- [X] T034 [US3] Add user_id validation and ownership checks to task operations
- [X] T035 [US3] Add validation and error handling to task operations

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T036 [P] Documentation updates in backend/README.md
- [X] T037 Create Dockerfile for containerization in backend/Dockerfile
- [X] T038 Create .env.example file in backend/.env.example
- [X] T039 [P] Additional unit tests in backend/tests/unit/
- [X] T040 Add error handling middleware in backend/src/api/middleware/error_handler.py
- [X] T041 Run quickstart.md validation to ensure all components work together

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US2 (models) and may integrate with US1 (health checks)

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Contract test for health endpoint in backend/tests/test_health.py"
Task: "Integration test for database connection in backend/tests/test_database_connection.py"

# Launch all models for User Story 1 together:
Task: "Implement health check endpoint in backend/src/api/routes/health.py"
Task: "Initialize database connection in backend/src/config/database.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence