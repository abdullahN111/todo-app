---
description: "Task list for JWT Verification (FastAPI Middleware) feature implementation"
---

# Tasks: JWT Verification (FastAPI Middleware)

**Input**: Design documents from `/specs/4-jwt-verification-middleware/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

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

- [x] T001 Create backend directory structure per implementation plan
- [x] T002 Initialize Python project with FastAPI dependencies in backend/requirements.txt
- [x] T003 [P] Configure environment variables for JWT verification in backend/.env.example
- [x] T004 Set up FastAPI application entry point in backend/src/main.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 [P] Create JWT verification middleware in backend/src/auth/middleware.py
- [x] T006 Create authentication dependencies in backend/src/auth/dependencies.py
- [x] T007 Create JWT and user context schemas in backend/src/auth/schemas.py
- [x] T008 Configure BETTER_AUTH_SECRET in backend/src/config/settings.py
- [x] T009 Set up dependency injection utilities in backend/src/api/deps.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Secure API Access with JWT Verification (Priority: P1) 🎯 MVP

**Goal**: Implement JWT verification middleware to validate tokens issued by Better Auth and reject unauthorized requests

**Independent Test**: Can be fully tested by sending requests with valid JWTs (should succeed) and requests with invalid/expired JWTs (should be rejected with 401).

### Implementation for User Story 1

- [x] T010 [P] [US1] Implement JWT token extraction from Authorization header in middleware
- [x] T011 [P] [US1] Implement JWT validation using BETTER_AUTH_SECRET in middleware
- [x] T012 [US1] Add token expiration validation to middleware
- [x] T013 [US1] Implement 401 response for invalid/missing tokens in middleware
- [x] T014 [US1] Add malformed token handling to middleware
- [x] T015 [US1] Test JWT verification with valid token (should allow access)
- [x] T016 [US1] Test JWT verification with invalid token (should return 401)
- [x] T017 [US1] Test JWT verification with missing token (should return 401)
- [x] T018 [US1] Test JWT verification with expired token (should return 401)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - User Identity Extraction & Context (Priority: P2)

**Goal**: Decode JWT payloads and attach user context to requests for authorization decisions

**Independent Test**: Can be tested by inspecting the request context in protected endpoints to verify that user identity and claims are properly attached.

### Implementation for User Story 2

- [x] T019 [P] [US2] Implement JWT payload decoding in middleware
- [x] T020 [P] [US2] Extract user identity from JWT claims in middleware
- [x] T021 [US2] Attach user context to request state in middleware
- [x] T022 [US2] Create dependency to access user context in route handlers
- [x] T023 [US2] Add user ID extraction from JWT subject claim
- [x] T024 [US2] Test user context availability in protected endpoints
- [x] T025 [US2] Test user ID accessibility for data isolation
- [x] T026 [US2] Test user claims accessibility for authorization

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Selective Endpoint Protection (Priority: P3)

**Goal**: Define which endpoints require authentication to provide flexibility between public and secured endpoints

**Independent Test**: Can be tested by verifying that public endpoints accept requests without authentication while protected endpoints enforce JWT verification.

### Implementation for User Story 3

- [x] T027 [P] [US3] Create protected route decorator/functionality
- [x] T028 [P] [US3] Implement public vs secured endpoint markers
- [x] T029 [US3] Add dependency injection for authentication requirement
- [x] T030 [US3] Create test public endpoint that doesn't require auth
- [x] T031 [US3] Create test protected endpoint that requires auth
- [x] T032 [US3] Test public endpoint accepts unauthenticated requests
- [x] T033 [US3] Test protected endpoint rejects unauthenticated requests
- [x] T034 [US3] Test protected endpoint accepts authenticated requests

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T035 [P] Update documentation with JWT middleware setup instructions in specs/4-jwt-verification-middleware/quickstart.md
- [x] T036 Code cleanup and refactoring of auth components
- [x] T037 Add comprehensive error messaging across auth flows
- [x] T038 [P] Create JWT utility functions for token operations
- [x] T039 Security hardening of JWT verification implementation
- [x] T040 Run quickstart validation to ensure auth flows work as documented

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
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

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
# Launch all middleware components together:
Task: "Implement JWT token extraction from Authorization header in middleware"
Task: "Implement JWT validation using BETTER_AUTH_SECRET in middleware"
Task: "Add malformed token handling to middleware"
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