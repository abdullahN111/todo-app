# Tasks: Frontend Auth-Aware API Client

**Feature**: 1-auth-aware-client | **Date**: 2026-01-25 | **Spec**: [specs/1-auth-aware-client/spec.md](specs/1-auth-aware-client/spec.md)

**Input**: Feature specification with user stories and requirements from `/specs/1-auth-aware-client/spec.md`

## Overview

Implementation of an auth-aware API client that extends the existing API client to inject JWT tokens from the auth session into request headers, creates a centralized request wrapper used across the app, implements global 401 interception and handling logic, syncs authenticated user identity with task API calls, enforces frontend-level user isolation in state and UI, adds UX fallback for expired tokens with auto-logout and redirect to signin, and documents auth flow, token usage, and error-handling behavior.

## Implementation Strategy

**MVP**: Focus on User Story 1 (Secure Authenticated Requests) first - implement the core authentication context, token management, and centralized API client with JWT injection.

**Incremental Delivery**:
- Phase 1-2: Foundation (auth context, token management, API client)
- Phase 3: User Story 1 (P1 - Secure Authenticated Requests)
- Phase 4: User Story 2 (P2 - Global 401 Handling)
- Phase 5: User Story 3 (P3 - User-Scoped Task Access)
- Phase 6: User Story 4 (P4 - Expired Session UX)
- Phase 7: Polish and testing

## Dependencies

- Completed: Next.js 14+ application with App Router
- Completed: Better Auth configured for backend authentication
- Completed: Existing API endpoints that expect JWT tokens
- Blocked by: None
- Blocks: None

## Parallel Execution Examples

**Per Story**:
- US1: Auth context, token manager, and API client can be implemented in parallel
- US2: Request and response interceptors can be developed in parallel
- US3: Task service and UI components can be developed in parallel
- US4: Error handling and UX components can be developed in parallel

## Phase 1: Setup (Project Initialization)

- [X] T001 Set up frontend project structure per implementation plan
- [X] T002 Install required dependencies (axios, react, next.js)
- [X] T003 Configure TypeScript and project settings
- [X] T004 Set up testing framework for auth-aware API client

## Phase 2: Foundational (Blocking Prerequisites)

- [X] T005 [P] Create authentication context interface in frontend/lib/auth/types.ts
- [X] T006 [P] Implement token storage security mechanisms in frontend/lib/auth/token-manager.ts
- [X] T007 Create API request context models in frontend/lib/auth/types.ts
- [X] T008 Set up error handling models in frontend/lib/auth/types.ts

## Phase 3: User Story 1 - Secure Authenticated Requests (Priority: P1)

**Goal**: As a frontend engineer building the Todo application, I want to ensure that all API requests include the authenticated user's JWT token so that the backend can properly authenticate and authorize each request.

**Independent Test**: Can be fully tested by inspecting network requests to verify that JWT tokens are attached to all API calls, and that the backend properly authenticates these requests.

- [X] T009 [US1] Implement authentication context provider in frontend/lib/auth/auth-provider.tsx
- [X] T010 [US1] Create centralized API client wrapper in frontend/lib/auth/api-client.ts
- [X] T011 [US1] Implement JWT token injection in API client in frontend/lib/auth/api-client.ts
- [X] T012 [US1] Create authentication state hook in frontend/lib/hooks/use-auth.ts
- [X] T013 [US1] Implement token validation before requests in frontend/lib/auth/token-manager.ts
- [X] T014 [US1] Add authentication utility functions in frontend/lib/utils/auth-utils.ts
- [X] T015 [US1] Create basic tests for JWT token attachment in frontend/tests/auth-api.test.ts
- [X] T016 [US1] Verify 100% of authenticated API requests include valid JWT tokens (SC-001)

## Phase 4: User Story 2 - Global Unauthorized Response Handling (Priority: P2)

**Goal**: As a frontend engineer, I want to handle unauthorized responses (401) globally across the application so that users are automatically logged out or redirected to login when their session expires.

**Independent Test**: Can be tested by simulating 401 responses and verifying that the global handler triggers the appropriate logout or refresh mechanism.

- [X] T017 [US2] Implement global request interceptors in frontend/lib/auth/interceptors.ts
- [X] T018 [US2] Implement global response interceptors in frontend/lib/auth/interceptors.ts
- [X] T019 [US2] Add 401 detection logic in response interceptors in frontend/lib/auth/interceptors.ts
- [X] T020 [US2] Implement session clearing on 401 responses in frontend/lib/auth/interceptors.ts
- [X] T021 [US2] Create automatic logout trigger in frontend/lib/utils/auth-utils.ts
- [X] T022 [US2] Add redirect to login functionality in frontend/lib/utils/auth-utils.ts
- [X] T023 [US2] Create comprehensive 401 handling tests in frontend/tests/global-401.test.ts
- [X] T024 [US2] Verify 100% of 401 responses trigger appropriate global handling (SC-002)

## Phase 5: User Story 3 - User-Scoped Task Access (Priority: P3)

**Goal**: As a frontend engineer, I want to ensure that all task requests are scoped to the currently logged-in user so that users can only see and interact with their own tasks in the UI.

**Independent Test**: Can be tested by verifying that the frontend only displays tasks belonging to the authenticated user and prevents UI-level access to other users' tasks.

- [X] T025 [US3] Update task service to respect user isolation in frontend/services/tasks/task-service.ts
- [X] T026 [US3] Implement user ID validation in task service in frontend/services/tasks/task-service.ts
- [X] T027 [US3] Create protected route component in frontend/components/auth/protected-route.tsx
- [X] T028 [US3] Implement user context validation in frontend/components/auth/auth-guard.tsx
- [X] T029 [US3] Add user-scoped filtering to task API calls in frontend/services/tasks/task-service.ts
- [X] T030 [US3] Create UI-level user isolation checks in frontend/components/tasks/task-list.tsx
- [X] T031 [US3] Add tests for user-scoped task access in frontend/tests/user-isolation.test.ts
- [X] T032 [US3] Verify 0% of cross-user data exposure occurs at the UI level (SC-004)

## Phase 6: User Story 4 - Expired Session User Experience (Priority: P4)

**Goal**: As an end user of the Todo application, I want clear feedback and a smooth transition when my session expires so that I understand what happened and can easily log back in.

**Independent Test**: Can be tested by simulating expired tokens and verifying the user experience is clear and helpful.

- [X] T033 [US4] Implement token expiration detection in frontend/lib/auth/token-manager.ts
- [X] T034 [US4] Add proactive token refresh mechanism in frontend/lib/utils/auth-utils.ts
- [X] T035 [US4] Create session expiration state management in frontend/lib/auth/types.ts
- [X] T036 [US4] Implement clear session expiration messaging in frontend/components/auth/expired-session.tsx
- [X] T037 [US4] Add redirect with explanation after session expiration in frontend/lib/utils/auth-utils.ts
- [X] T038 [US4] Create seamless login after session expiration in frontend/pages/auth/login.tsx
- [X] T039 [US4] Add expired session tests in frontend/tests/expired-session.test.ts
- [X] T040 [US4] Verify users see clear session expiration messages in 100% of scenarios (SC-003)

## Phase 7: Polish & Cross-Cutting Concerns

- [X] T041 Update documentation to reflect auth-aware API client implementation
- [X] T042 Add performance monitoring for auth token injection
- [X] T043 Create integration tests for complete auth flow
- [X] T044 Optimize token refresh to achieve 95% seamless refresh rate (SC-005)
- [X] T045 Reduce authentication-related API failures to less than 1% (SC-006)
- [X] T046 Ensure login after expiration completes within 30 seconds (SC-007)
- [X] T047 Run full test suite to ensure no regressions
- [X] T048 Perform security review of token storage mechanisms
- [X] T049 Document auth flow, token usage, and error-handling behavior

## Task Completion Checklist

- [X] Each user story has complete implementation tasks (models, services, endpoints)
- [X] All tasks include specific file paths
- [X] Parallelizable tasks marked with [P] flag
- [X] User story tasks marked with [US#] labels
- [X] Dependencies between phases identified
- [X] Independent test criteria defined for each user story
- [X] MVP scope identified (US1 tasks)
- [X] All tasks follow checklist format: `- [ ] T### [flags] [labels] Description with file path`