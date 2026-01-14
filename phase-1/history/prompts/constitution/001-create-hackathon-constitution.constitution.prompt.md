---
id: 001
title: Create Hackathon Constitution
stage: constitution
date: 2026-01-14
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: main
user: Claude Sonnet 4.5
command: sp.constitution
labels: [constitution, hackathon, setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

You are Claude Code.

Create a **Spec-Kit Plus Constitution** for **Hackathon 2 – Phase 1**.

Project:
An **In-Memory Python Console Todo Application**.

Rules you MUST follow while writing the constitution:
- This is **Spec-Driven Development**
- The developer is **NOT allowed to write code manually**
- All implementation will be generated from specs only
- Data must live **only in memory**
- No databases, no files, no APIs, no web frameworks
- Python standard library only
- Console-based interactive program

The constitution must clearly define:
- Core principles
- Non-negotiable constraints
- Quality and design rules
- Error handling expectations
- Scope limits (what is explicitly forbidden)

Output format:
- Markdown
- Clear sections
- Professional, enforceable language

Do NOT generate any code.
Only output the Constitution.

## Response snapshot

Created the Hackathon 2 – Phase 1 Constitution for the In-Memory Python Console Todo Application with the following key sections:

- Core Principles (Spec-Driven Development, Memory-Only Data Persistence, Console-Based Interface, Python Standard Library Only, Test-First Development, Error Handling)
- Constraints and Boundaries (Forbidden Elements and Permitted Technologies)
- Development Workflow (Implementation Standards and Quality Assurance)
- Governance (Constitutional authority and amendment process)

## Outcome

- ✅ Impact: Created foundational constitution document for the Hackathon 2 project
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with complete constitution
- 🔁 Next prompts: Ready to proceed with spec creation based on constitution
- 🧠 Reflection: Constitution clearly defines boundaries and principles for the project

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin spec creation process