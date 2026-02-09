---
id: 1
title: "amend-constitution-todo-app-phase-ii"
stage: "constitution"
date: "2026-01-19"
surface: "agent"
model: "Claude Sonnet 4.5"
feature: "none"
branch: "main"
user: "uni-tech"
command: "sp.constitution"
labels: ["constitution", "todo-app", "full-stack", "auth"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - ".specify/memory/constitution.md"
tests: []
---

# PHR: Amend Constitution for Todo App Phase II

## Outcome
Successfully updated the project constitution to reflect the specific requirements for the Todo App Phase II project, transforming it from a generic template to a specific constitution for an authenticated full-stack web application.

## Evaluation
The constitution was successfully updated with specific principles for the Todo App Phase II project:
- Added 6 core principles specific to the project requirements
- Defined technology stack requirements (Next.js, FastAPI, Better Auth, SQLModel, Neon PostgreSQL)
- Established development workflow and scope guidelines
- Created a detailed Sync Impact Report showing all changes
- Maintained proper versioning and governance structure

## Prompt Text
```
Hackathon 2: Phase II (Full-Stack Todo App)

Project:
Todo App Phase II — Authenticated Full-Stack Web Application

Objective:
Extend Phase I into a secure, multi-user Todo system using spec-driven development only.

Principles:

Spec-Kit Plus + Claude Code only (no manual coding)

Clear frontend/backend separation

JWT-based authentication (stateless backend)

Strict user data isolation

Incremental, verifiable specs

Tech Stack:

Frontend: Next.js (App Router)

Backend: FastAPI

Auth: Better Auth (JWT)

ORM: SQLModel

DB: Neon Serverless PostgreSQL

Scope:

User signup & login

Auth-protected CRUD for todos

User-owned task isolation

Out of Scope:

AI features

Deployment / DevOps

Advanced task features

Success Criteria:

Secure authentication

Users access only their own todos

Fully spec-driven, reproducible system
```

## Response Text
Updated the constitution file with specific principles and requirements for the Todo App Phase II project, including:
- 6 core principles covering spec-driven development, frontend/backend separation, JWT auth, data isolation, etc.
- Technology stack requirements section
- Development workflow and scope section
- Detailed sync impact report
- Proper versioning and governance