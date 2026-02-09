# Implementation Plan: Frontend Auth-Aware API Client

**Branch**: `1-auth-aware-client` | **Date**: 2026-01-25 | **Spec**: [specs/1-auth-aware-client/spec.md](specs/1-auth-aware-client/spec.md)
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of an auth-aware API client that extends the existing API client to inject JWT tokens from the auth session into request headers, creates a centralized request wrapper used across the app, implements global 401 interception and handling logic, syncs authenticated user identity with task API calls, enforces frontend-level user isolation in state and UI, adds UX fallback for expired tokens with auto-logout and redirect to signin, and documents auth flow, token usage, and error-handling behavior. This ensures compliance with the constitution's principles of JWT-based authentication (III) and strict user data isolation (IV).

## Technical Context

**Language/Version**: TypeScript 5.x, JavaScript ES2022
**Primary Dependencies**: Next.js 14+, React 18+, Better Auth client, axios/fetch, SWR/react-query for data fetching
**Storage**: Browser localStorage/sessionStorage with security considerations, httpOnly cookies where possible
**Testing**: Jest, React Testing Library, Cypress for end-to-end tests
**Target Platform**: Modern web browsers (Chrome, Firefox, Safari, Edge)
**Project Type**: Web application frontend (Next.js app router) communicating with FastAPI backend
**Performance Goals**: Minimal overhead for auth token injection (<5ms per request), seamless token refresh without user interruption
**Constraints**: Must comply with JWT-based authentication (III) and strict user data isolation (IV) principles from constitution, secure token storage to prevent XSS attacks
**Scale/Scope**: Support all authenticated API endpoints for the Todo application, handle concurrent requests safely

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **III. JWT-Based Authentication (Stateless Backend)**: Implementation must use JWT tokens in accordance with backend expectations; token validation and refresh mechanisms must align with stateless backend architecture
- **IV. Strict User Data Isolation**: Frontend must respect backend's user isolation by ensuring UI only displays user's own data; proper scoping of requests to authenticated user
- **II. Clear Frontend/Backend Separation**: Implementation maintains clean separation with communication only through well-defined API contracts; no backend logic in frontend
- **V. Incremental, Verifiable Specifications**: Implementation follows spec-driven approach with clear acceptance criteria for auth handling
- **VI. Full-Stack Integration Focus**: Solution integrates seamlessly with existing backend API expecting JWT tokens

## Project Structure

### Documentation (this feature)

```text
specs/1-auth-aware-client/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (frontend application)

```text
frontend/
├── lib/
│   ├── auth/
│   │   ├── api-client.ts          # Centralized auth-aware API client wrapper
│   │   ├── auth-provider.tsx      # Authentication context provider
│   │   ├── token-manager.ts       # JWT token storage and management
│   │   ├── interceptors.ts        # Global request/response interceptors
│   │   └── types.ts               # Authentication-related types
│   ├── hooks/
│   │   └── use-auth.ts            # Authentication state hook
│   └── utils/
│       └── auth-utils.ts          # Authentication utility functions
├── services/
│   ├── api/
│   │   ├── client.ts              # Base API client with auth integration
│   │   ├── auth-interceptor.ts    # Authentication interceptor logic
│   │   └── types.ts               # API response types
│   └── tasks/
│       └── task-service.ts        # Task service respecting user isolation
├── components/
│   └── auth/
│       ├── protected-route.tsx    # Component for protecting routes
│       └── auth-guard.tsx         # Authentication guard component
└── pages/
    ├── api/
    │   └── auth/
    │       └── [...auth].ts       # Better Auth API routes
    └── auth/
        ├── login.tsx              # Login page with error handling
        └── logout.tsx             # Logout page/handler
```

**Structure Decision**: Selected frontend structure with centralized auth-aware API client that handles JWT token injection, global interceptors for 401 handling, and authentication context for managing user state. The structure separates concerns between token management, API communication, and UI-level access control.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Multiple storage mechanisms | Different security requirements for different token types | Single storage approach insufficient for httpOnly + client-accessible needs |
| Global interceptors | Consistent handling of auth across all requests | Per-request handling leads to inconsistencies and missed cases |