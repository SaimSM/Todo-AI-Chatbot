---
id: 1
title: Update project constitution for Phase III AI Chatbot
stage: constitution
date: 2026-01-28
surface: agent
model: Gemini
feature: none
branch: master
user: null
command: /sp.constitution
labels: [constitution, setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
 - .specify/templates/spec-template.md
 - .specify/templates/tasks-template.md
tests:
 - 
---

## Prompt

/sp.constitution Phase III Constitution — AI Chatbot with MCP

Non-Negotiable Rules:
- Spec-driven development only
- No manual coding
- Stateless backend architecture
- All conversation state must persist in the database
- MCP tools must be stateless
- AI agents may only act via MCP tools
- Authentication is mandatory on all endpoints
- User isolation must be enforced at every layer

Allowed Technologies:
- Frontend: OpenAI ChatKit
- Backend: FastAPI (Python)
- AI Logic: OpenAI Agents SDK
- MCP Server: Official MCP SDK
- ORM: SQLModel
- Database: Neon PostgreSQL
- Auth: Better Auth with JWT

Disallowed:
- Server-side session memory
- Direct database access by the agent
- Tool logic embedded inside the agent
- Hardcoded secrets or credentials
- Bypassing MCP tools for task operations

This constitution applies to Phase III only.

## Response snapshot

Updated the project constitution and aligned the plan, spec, and tasks templates with the new principles.

## Outcome

- ✅ Impact: {{OUTCOME_IMPACT}}
- 🧪 Tests: {{TESTS_SUMMARY}}
- 📁 Files: {{FILES_SUMMARY}}
- 🔁 Next prompts: {{NEXT_PROMPTS}}
- 🧠 Reflection: {{REFLECTION_NOTE}}

## Evaluation notes (flywheel)

- Failure modes observed: {{FAILURE_MODES}}
- Graders run and results (PASS/FAIL): {{GRADER_RESULTS}}
- Prompt variant (if applicable): {{PROMPT_VARIANT_ID}}
- Next experiment (smallest change to try): {{NEXT_EXPERIMENT}}
