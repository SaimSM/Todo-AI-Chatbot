<!--
---
version_change: "0.0.0 → 1.0.0"
modified_principles:
  - "[PRINCIPLE_1_NAME]" → "I. Spec-Driven Development"
  - "[PRINCIPLE_2_NAME]" → "II. No Manual Coding"
  - "[PRINCIPLE_3_NAME]" → "III. Stateless Backend Architecture"
  - "[PRINCIPLE_4_NAME]" → "IV. Persistent Conversation State"
  - "[PRINCIPLE_5_NAME]" → "V. Stateless MCP Tools"
  - "[PRINCIPLE_6_NAME]" → "VI. Tool-Based Agent Actions"
added_sections:
  - "VII. Mandatory Authentication"
  - "VIII. User Isolation"
  - "Allowed Technologies"
  - "Disallowed Technologies"
removed_sections:
  - "[SECTION_2_NAME]"
  - "[SECTION_3_NAME]"
templates_requiring_updates:
  - "✅ .specify/templates/plan-template.md"
  - "✅ .specify/templates/spec-template.md"
  - "✅ .specify/templates/tasks-template.md"
todos: []
---
-->
# AI Chatbot with MCP Constitution

## Core Principles

### I. Spec-Driven Development
Spec-driven development only. All work must begin from a specification.

### II. No Manual Coding
No manual coding. AI agents must perform all development tasks.

### III. Stateless Backend Architecture
The backend architecture must be stateless.

### IV. Persistent Conversation State
All conversation state must persist in the database.

### V. Stateless MCP Tools
MCP tools must be stateless.

### VI. Tool-Based Agent Actions
AI agents may only act via MCP tools.

### VII. Mandatory Authentication
Authentication is mandatory on all endpoints.

### VIII. User Isolation
User isolation must be enforced at every layer.

## Allowed Technologies

- **Frontend**: OpenAI ChatKit
- **Backend**: FastAPI (Python)
- **AI Logic**: OpenAI Agents SDK
- **MCP Server**: Official MCP SDK
- **ORM**: SQLModel
- **Database**: Neon PostgreSQL
- **Auth**: Better Auth with JWT

## Disallowed Technologies

- Server-side session memory
- Direct database access by the agent
- Tool logic embedded inside the agent
- Hardcoded secrets or credentials
- Bypassing MCP tools for task operations

## Governance

This constitution applies to Phase III only.

**Version**: 1.0.0 | **Ratified**: 2026-01-28 | **Last Amended**: 2026-01-28