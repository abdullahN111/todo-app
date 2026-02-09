# Implementation Plan: Frontend Foundation (Next.js App Router)

**Branch**: `3-frontend-foundation` | **Date**: 2026-01-19 | **Spec**: [link](../spec.md)
**Input**: Feature specification from `/specs/3-frontend-foundation/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement a Next.js 16+ project using the App Router with global layouts, routing structure, and base page shell. Build core Todo UI components for task list, add, edit, and delete views with basic client-side state handling. Create an unauthenticated API client to communicate with the FastAPI backend and handle loading, empty, and error states consistently across the UI.

## Technical Context

**Language/Version**: TypeScript 5.0+ (with React 18+)
**Primary Dependencies**: Next.js 16+, React, App Router, Tailwind CSS or similar styling solution
**Storage**: Client-side state management (React state, Zustand, or Context API)
**Testing**: Jest, React Testing Library for unit/component testing
**Target Platform**: Web browser (SSR/SSG capable)
**Project Type**: web - frontend application with API integration
**Performance Goals**: Initial page load under 3 seconds, interactive within 5 seconds, 99% uptime for static assets
**Constraints**: <500ms response time for UI interactions, <5MB total bundle size, mobile-responsive design
**Scale/Scope**: Support up to 10,000 tasks per user session, handle concurrent operations gracefully

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Spec-Kit Plus + Claude Code Only: Following spec-driven development approach
- ✅ Clear Frontend/Backend Separation: Frontend implemented with Next.js App Router as UI layer, communicates with FastAPI backend via API calls
- ✅ JWT-Based Authentication: Will be implemented in future phase (currently unauthenticated as specified)
- ✅ Strict User Data Isolation: Data isolation handled by backend API, frontend only displays data from API responses
- ✅ Incremental, Verifiable Specifications: Following spec requirements step-by-step
- ✅ Full-Stack Integration Focus: Frontend designed to integrate with existing FastAPI backend services

## Project Structure

### Documentation (this feature)
```text
specs/3-frontend-foundation/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)
```text
frontend/
├── public/
│   ├── favicon.ico
│   └── robots.txt
├── src/
│   ├── app/                 # Next.js 16+ App Router pages
│   │   ├── layout.tsx       # Global layout component
│   │   ├── page.tsx         # Home page
│   │   ├── globals.css      # Global styles
│   │   ├── loading.tsx      # Global loading component
│   │   ├── error.tsx        # Global error component
│   │   └── todos/
│   │       ├── page.tsx     # Todos list page
│   │       ├── layout.tsx   # Todos section layout
│   │       └── [id]/
│   │           └── page.tsx # Individual todo page
│   ├── components/
│   │   ├── ui/              # Reusable UI components
│   │   │   ├── Button.tsx
│   │   │   ├── Card.tsx
│   │   │   ├── Input.tsx
│   │   │   └── LoadingSpinner.tsx
│   │   ├── Task/
│   │   │   ├── TaskList.tsx
│   │   │   ├── TaskItem.tsx
│   │   │   ├── TaskForm.tsx
│   │   │   └── TaskActions.tsx
│   │   └── Layout/
│   │       ├── Header.tsx
│   │       └── Navigation.tsx
│   ├── lib/
│   │   ├── api.ts           # API client for backend communication
│   │   ├── types.ts         # TypeScript type definitions
│   │   └── store.ts         # Client-side state management
│   ├── hooks/
│   │   └── useTask.ts       # Custom hook for task operations
│   └── services/
│       └── taskService.ts   # Task-related business logic
├── package.json
├── next.config.js
├── tsconfig.json
├── tailwind.config.js
└── README.md
```

**Structure Decision**: Web application structure with Next.js App Router following recommended best practices. Components are organized by type (UI, Task, Layout) and functionality is separated into lib (utilities/types), hooks (custom React hooks), and services (business logic). Pages are organized using the App Router file structure.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [None] | [N/A] | [N/A] |