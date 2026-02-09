---
description: "Task list for Frontend Foundation (Next.js App Router) implementation"
---

# Tasks: Frontend Foundation (Next.js App Router)

**Input**: Design documents from `/specs/3-frontend-foundation/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification did not explicitly request test tasks, but considering the importance of reliability for a frontend application, we'll include component and integration tests.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `frontend/src/`, `frontend/tests/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create frontend project structure per implementation plan in frontend/
- [X] T002 Initialize Next.js 16+ project with TypeScript, Tailwind CSS dependencies in frontend/package.json
- [X] T003 [P] Configure linting and formatting tools (ESLint, Prettier) in frontend/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Setup Next.js App Router configuration in frontend/next.config.js
- [X] T005 [P] Configure global styles and Tailwind CSS in frontend/src/app/globals.css and frontend/tailwind.config.js
- [X] T006 [P] Setup API client for backend communication in frontend/src/lib/api.ts
- [X] T007 Create TypeScript type definitions for Task entity in frontend/src/lib/types.ts
- [X] T008 Setup client-side state management solution in frontend/src/lib/store.ts
- [X] T009 Configure environment variables management in frontend/.env.local

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Application Shell & Routing (Priority: P1) 🎯 MVP

**Goal**: Next.js 16+ application with App Router setup, global layouts, and page structure to serve as the foundation for the todo application

**Independent Test**: The application can be started successfully and navigates between different pages. Developers can access the main todo views through the routing system.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Component test for global layout in frontend/tests/layout.test.tsx
- [X] T011 [P] [US1] Integration test for routing functionality in frontend/tests/routing.test.tsx

### Implementation for User Story 1

- [X] T012 [US1] Implement global layout component in frontend/src/app/layout.tsx
- [X] T013 [US1] Create home page component in frontend/src/app/page.tsx
- [X] T014 [US1] Add loading and error boundary components in frontend/src/app/loading.tsx and frontend/src/app/error.tsx
- [X] T015 [US1] Implement todos section layout in frontend/src/app/todos/layout.tsx
- [X] T016 [US1] Create todos list page in frontend/src/app/todos/page.tsx
- [X] T017 [US1] Add individual todo page in frontend/src/app/todos/[id]/page.tsx

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Todo User Interface (Priority: P2)

**Goal**: UI components for displaying tasks, adding new tasks, and managing existing tasks with basic state management to handle task operations

**Independent Test**: The UI components can be rendered in isolation, display tasks correctly, and allow users to add, edit, and delete tasks with proper state management.

### Tests for User Story 2 ⚠️

- [X] T018 [P] [US2] Component test for TaskList component in frontend/tests/components/task-list.test.tsx
- [X] T019 [P] [US2] Component test for TaskForm component in frontend/tests/components/task-form.test.tsx
- [X] T020 [P] [US2] Component test for TaskItem component in frontend/tests/components/task-item.test.tsx

### Implementation for User Story 2

- [X] T021 [P] [US2] Create reusable UI components: Button, Card, Input in frontend/src/components/ui/
- [X] T022 [P] [US2] Create LoadingSpinner component in frontend/src/components/ui/LoadingSpinner.tsx
- [X] T023 [P] [US2] Implement TaskList component in frontend/src/components/Task/TaskList.tsx
- [X] T024 [P] [US2] Implement TaskItem component in frontend/src/components/Task/TaskItem.tsx
- [X] T025 [US2] Implement TaskForm component in frontend/src/components/Task/TaskForm.tsx
- [X] T026 [US2] Implement TaskActions component in frontend/src/components/Task/TaskActions.tsx
- [X] T027 [US2] Create Header and Navigation layout components in frontend/src/components/Layout/
- [X] T028 [US2] Implement basic state management for tasks in frontend/src/lib/store.ts

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - API Client Integration (Priority: P3)

**Goal**: HTTP client that communicates with the backend API to perform CRUD operations on tasks without authentication, including proper error and loading state handling

**Independent Test**: The API client can successfully send requests to the backend, handle responses, and properly display loading and error states in the UI.

### Tests for User Story 3 ⚠️

- [X] T029 [P] [US3] Contract test for API client methods in frontend/tests/api.test.ts
- [X] T030 [P] [US3] Integration test for task CRUD operations in frontend/tests/integration/task-crud.test.ts
- [X] T031 [P] [US3] Error handling test for API client in frontend/tests/api-error-handling.test.ts

### Implementation for User Story 3

- [X] T032 [US3] Enhance API client with CRUD methods for tasks in frontend/src/lib/api.ts
- [X] T033 [US3] Implement task service with business logic in frontend/src/services/taskService.ts
- [X] T034 [US3] Create custom hook for task operations in frontend/src/hooks/useTask.ts
- [X] T035 [US3] Add error and loading state handling to Task components
- [X] T036 [US3] Integrate API client with TaskList component for fetching tasks
- [X] T037 [US3] Integrate API client with TaskForm component for creating/updating tasks
- [X] T038 [US3] Integrate API client with TaskActions component for deleting tasks
- [X] T039 [US3] Implement optimistic updates for better UX in frontend/src/lib/store.ts

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T040 [P] Documentation updates in frontend/README.md
- [X] T041 Create .env.example file in frontend/.env.example
- [X] T042 [P] Additional unit tests in frontend/tests/unit/
- [X] T043 Add error handling middleware for UI in frontend/src/components/ErrorBoundary.tsx
- [X] T044 Add input validation to forms in frontend/src/components/Task/TaskForm.tsx
- [X] T045 Run quickstart.md validation to ensure all components work together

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 (layout structure)
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US1/US2 (components to integrate with)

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
- UI components within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 2

```bash
# Launch all UI components for User Story 2 together:
Task: "Create reusable UI components: Button, Card, Input in frontend/src/components/ui/"
Task: "Create LoadingSpinner component in frontend/src/components/ui/LoadingSpinner.tsx"

# Launch all task-specific components together:
Task: "Implement TaskList component in frontend/src/components/Task/TaskList.tsx"
Task: "Implement TaskItem component in frontend/src/components/Task/TaskItem.tsx"
Task: "Implement TaskForm component in frontend/src/components/Task/TaskForm.tsx"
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