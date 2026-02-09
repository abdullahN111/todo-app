# Tasks: Enforcing User Isolation

**Feature**: 5-user-isolation | **Date**: 2026-01-25 | **Spec**: [specs/5-user-isolation/spec.md](specs/5-user-isolation/spec.md)

**Input**: Feature specification with user stories and requirements from `/specs/5-user-isolation/spec.md`

## Overview

Implementation of user isolation by updating all task-related endpoints to derive user identity from the verified JWT context, validating that the `user_id` path parameter matches the authenticated user from the token, refactoring database queries to always filter tasks by authenticated user ownership, adding explicit ownership checks before update, delete, and complete operations, and returning consistent 403/404 responses for cross-user access attempts.

## Implementation Strategy

**MVP**: Focus on User Story 1 (Secure User Data Access) first - implement the core model changes, service layer validation, and basic endpoint protection.

**Incremental Delivery**:
- Phase 1-2: Foundation (models, service layer)
- Phase 3: User Story 1 (P1 - Secure User Data Access)
- Phase 4: User Story 2 (P2 - Protected Task Operations)
- Phase 5: User Story 3 (P3 - Proper Authorization Error Handling)
- Phase 6: Polish and testing

## Dependencies

- Completed: 4-jwt-verification-middleware feature (JWT verification infrastructure)
- Blocked by: None
- Blocks: None

## Parallel Execution Examples

**Per Story**:
- US1: Model updates, service layer changes, and endpoint implementations can be done in parallel
- US2: Update and delete operations can be implemented in parallel after foundational work
- US3: Error handling and logging can be added in parallel with other stories

## Phase 1: Setup (Project Initialization)

- [X] T001 Set up backend project structure per implementation plan
- [X] T002 Verify JWT verification middleware from 4-jwt-verification-middleware is available
- [X] T003 Configure database connection for user isolation feature
- [X] T004 Set up testing framework for user isolation tests

## Phase 2: Foundational (Blocking Prerequisites)

- [X] T005 [P] Update Task model to include user_id field for ownership tracking in backend/src/models/task_model.py
- [X] T006 [P] Create user context dependency for extracting JWT user identity in backend/src/api/deps.py
- [X] T007 Create path parameter validation dependency in backend/src/api/deps.py
- [X] T008 Update database session dependency to support user filtering in backend/src/database.py

## Phase 3: User Story 1 - Secure User Data Access (Priority: P1)

**Goal**: As a legitimate user of the Todo application, I want to ensure that I can only access my own tasks and data so that other users' information remains private and secure.

**Independent Test**: Can be fully tested by attempting to access tasks belonging to different users and verifying that only the authenticated user's tasks are accessible.

- [X] T009 [US1] Update task service to filter queries by user ownership in backend/src/services/task_service.py
- [X] T010 [US1] Implement get_user_tasks function with user_id filtering in backend/src/services/task_service.py
- [X] T011 [US1] Implement get_user_task_by_id function with ownership validation in backend/src/services/task_service.py
- [X] T012 [US1] Update task endpoints to use user context dependency in backend/src/api/routes/tasks.py
- [X] T013 [US1] Implement GET /users/{user_id}/tasks/ endpoint with user filtering in backend/src/api/routes/tasks.py
- [X] T014 [US1] Implement GET /users/{user_id}/tasks/{task_id} endpoint with ownership check in backend/src/api/routes/tasks.py
- [X] T015 [US1] Add path parameter validation to ensure user_id matches JWT identity in backend/src/api/routes/tasks.py
- [X] T016 [US1] Create basic tests for user data access in backend/tests/test_user_isolation.py

## Phase 4: User Story 2 - Protected Task Operations (Priority: P2)

**Goal**: As a backend engineer, I want all task operations (create, read, update, delete) to enforce user ownership checks so that unauthorized cross-user modifications are prevented.

**Independent Test**: Can be tested by performing all CRUD operations with different user contexts and verifying that only operations on owned resources succeed.

- [X] T017 [US2] Update task service to include user_id when creating tasks in backend/src/services/task_service.py
- [X] T018 [US2] Implement create_user_task function with user ownership assignment in backend/src/services/task_service.py
- [X] T019 [US2] Implement update_user_task function with ownership validation in backend/src/services/task_service.py
- [X] T020 [US2] Implement delete_user_task function with ownership validation in backend/src/services/task_service.py
- [X] T021 [US2] Implement POST /users/{user_id}/tasks/ endpoint with ownership assignment in backend/src/api/routes/tasks.py
- [X] T022 [US2] Implement PUT /users/{user_id}/tasks/{task_id} endpoint with ownership validation in backend/src/api/routes/tasks.py
- [X] T023 [US2] Implement DELETE /users/{user_id}/tasks/{task_id} endpoint with ownership validation in backend/src/api/routes/tasks.py
- [X] T024 [US2] Add comprehensive CRUD operation tests in backend/tests/test_task_operations.py

## Phase 5: User Story 3 - Proper Authorization Error Handling (Priority: P3)

**Goal**: As a frontend developer, I want clear and consistent authorization errors when access violations occur so that I can provide appropriate feedback to users without exposing sensitive information.

**Independent Test**: Can be tested by triggering various authorization violations and verifying that appropriate error responses are returned without exposing internal details.

- [X] T025 [US3] Update error handling to return 403 for path parameter mismatches in backend/src/api/routes/tasks.py
- [X] T026 [US3] Update error handling to return 404 for non-owned resource access in backend/src/api/routes/tasks.py
- [X] T027 [US3] Add logging for authorization violations in backend/src/api/routes/tasks.py
- [X] T028 [US3] Create authorization error tests in backend/tests/test_error_handling.py
- [X] T029 [US3] Add generic error message responses to prevent information leakage in backend/src/api/routes/tasks.py

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T030 Update API documentation to reflect user isolation changes
- [X] T031 Add performance monitoring for authorization checks
- [X] T032 Create integration tests for complete user isolation workflow
- [X] T033 Add database indexes for user_id field in backend/src/models/task_model.py
- [X] T034 Update README with user isolation implementation details
- [X] T035 Run full test suite to ensure no regressions
- [X] T036 Perform security review of user isolation implementation
- [X] T037 Document user isolation API contract in specs/5-user-isolation/contracts/

## Task Completion Checklist

- [ ] Each user story has complete implementation tasks (models, services, endpoints)
- [ ] All tasks include specific file paths
- [ ] Parallelizable tasks marked with [P] flag
- [ ] User story tasks marked with [US#] labels
- [ ] Dependencies between phases identified
- [ ] Independent test criteria defined for each user story
- [ ] MVP scope identified (US1 tasks)
- [ ] All tasks follow checklist format: `- [ ] T### [flags] [labels] Description with file path`