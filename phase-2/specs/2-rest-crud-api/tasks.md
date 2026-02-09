---
description: "Task list for REST CRUD API implementation"
---

# Tasks: REST CRUD API Implementation

**Input**: Design documents from `/specs/2-rest-crud-api/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification did not explicitly request test tasks, but considering the importance of reliability for an API feature, we'll include contract and integration tests.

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

- [X] T001 Create tasks_v2.py file for new REST API endpoints in backend/src/api/routes/tasks_v2.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T002 [P] Create API-specific Pydantic models for request/response validation in backend/src/models/task_api.py
- [X] T003 Update main.py to include the new API routes at /api prefix in backend/src/main.py
- [X] T004 Create API-specific database service functions in backend/src/api/services/task_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Task Listing (Priority: P1) 🎯 MVP

**Goal**: Retrieve all tasks for a specific user via a REST API endpoint that follows proper HTTP conventions

**Independent Test**: Developers can make a GET request to `/api/{user_id}/tasks` and receive a properly formatted list of tasks belonging to that user, with appropriate HTTP status codes.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T005 [P] [US1] Contract test for GET /api/{user_id}/tasks endpoint in backend/tests/test_rest_api.py
- [X] T006 [P] [US1] Integration test for task listing functionality in backend/tests/test_tasks_v2.py

### Implementation for User Story 1

- [X] T007 [US1] Implement GET /api/{user_id}/tasks endpoint in backend/src/api/routes/tasks_v2.py
- [X] T008 [US1] Add user_id validation to task listing in backend/src/api/routes/tasks_v2.py
- [X] T009 [US1] Add database query scoping by user_id in backend/src/api/services/task_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Individual Task Retrieval (Priority: P2)

**Goal**: Retrieve a specific task by its ID for a particular user via a REST API endpoint

**Independent Test**: Developers can make a GET request to `/api/{user_id}/tasks/{task_id}` and receive the specific task data, or an appropriate error if the task doesn't exist.

### Tests for User Story 2 ⚠️

- [X] T010 [P] [US2] Contract test for GET /api/{user_id}/tasks/{id} endpoint in backend/tests/test_rest_api.py
- [X] T011 [P] [US2] Integration test for individual task retrieval in backend/tests/test_tasks_v2.py

### Implementation for User Story 2

- [X] T012 [US2] Implement GET /api/{user_id}/tasks/{id} endpoint in backend/src/api/routes/tasks_v2.py
- [X] T013 [US2] Add validation for task existence in backend/src/api/routes/tasks_v2.py
- [X] T014 [US2] Add database query to retrieve specific task by user_id and task_id in backend/src/api/services/task_service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Task Management Operations (Priority: P3)

**Goal**: Create, update, and delete tasks for a specific user via REST API endpoints that follow proper HTTP conventions

**Independent Test**: Developers can create, update, and delete tasks through the respective API endpoints with appropriate HTTP status codes and validation.

### Tests for User Story 3 ⚠️

- [X] T015 [P] [US3] Contract test for POST /api/{user_id}/tasks endpoint in backend/tests/test_rest_api.py
- [X] T016 [P] [US3] Contract test for PUT /api/{user_id}/tasks/{id} endpoint in backend/tests/test_rest_api.py
- [X] T017 [P] [US3] Contract test for DELETE /api/{user_id}/tasks/{id} endpoint in backend/tests/test_rest_api.py
- [X] T018 [P] [US3] Integration test for task management operations in backend/tests/test_tasks_v2.py

### Implementation for User Story 3

- [X] T019 [US3] Implement POST /api/{user_id}/tasks endpoint in backend/src/api/routes/tasks_v2.py
- [X] T020 [US3] Implement PUT /api/{user_id}/tasks/{id} endpoint in backend/src/api/routes/tasks_v2.py
- [X] T021 [US3] Implement DELETE /api/{user_id}/tasks/{id} endpoint in backend/src/api/routes/tasks_v2.py
- [X] T022 [US3] Add validation for POST/PUT request data in backend/src/api/routes/tasks_v2.py
- [X] T023 [US3] Add database service functions for create/update/delete operations in backend/src/api/services/task_service.py
- [X] T024 [US3] Add proper HTTP status codes (201, 204) for create/delete operations in backend/src/api/routes/tasks_v2.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Task State Management (Priority: P4)

**Goal**: Update the completion state of a specific task via a dedicated REST API endpoint

**Independent Test**: Developers can make a PATCH request to `/api/{user_id}/tasks/{task_id}/complete` to update the completion status of a task.

### Tests for User Story 4 ⚠️

- [X] T025 [P] [US4] Contract test for PATCH /api/{user_id}/tasks/{id}/complete endpoint in backend/tests/test_rest_api.py
- [X] T026 [P] [US4] Integration test for task state management in backend/tests/test_tasks_v2.py

### Implementation for User Story 4

- [X] T027 [US4] Implement PATCH /api/{user_id}/tasks/{id}/complete endpoint in backend/src/api/routes/tasks_v2.py
- [X] T028 [US4] Add validation for completion state updates in backend/src/api/routes/tasks_v2.py
- [X] T029 [US4] Add database service function for updating task completion state in backend/src/api/services/task_service.py
- [X] T030 [US4] Add proper response with updated task data in backend/src/api/routes/tasks_v2.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T031 [P] Update documentation in backend/README.md to include new API endpoints
- [X] T032 Add comprehensive error handling for all endpoints in backend/src/api/routes/tasks_v2.py
- [X] T033 Add input sanitization and validation middleware if needed in backend/src/api/middleware/
- [X] T034 [P] Additional unit tests in backend/tests/unit/
- [X] T035 Add API documentation updates to reflect new endpoints
- [X] T036 Run quickstart.md validation to ensure all components work together

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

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
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for GET /api/{user_id}/tasks endpoint in backend/tests/test_rest_api.py"
Task: "Integration test for task listing functionality in backend/tests/test_tasks_v2.py"

# Launch all models for User Story 1 together:
Task: "Create API-specific Pydantic models for request/response validation in backend/src/models/task_api.py"
Task: "Implement GET /api/{user_id}/tasks endpoint in backend/src/api/routes/tasks_v2.py"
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
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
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