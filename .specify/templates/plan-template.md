# Implementation Plan: [FEATURE]

**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [link]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

[Extract from feature spec: primary requirement + technical approach from research]

## Technical Context

**Language/Version**: Python (FastAPI)
**Primary Dependencies**: FastAPI, SQLModel, OpenAI Agents SDK, Official MCP SDK, Better Auth with JWT
**Storage**: Neon PostgreSQL
**Testing**: pytest
**Target Platform**: Web
**Project Type**: Web Application (FastAPI Backend + OpenAI ChatKit Frontend)
**Performance Goals**: [domain-specific, e.g., 1000 req/s, <200ms p95 or NEEDS CLARIFICATION]
**Constraints**: [domain-specific, e.g., <100MB memory, or NEEDS CLARIFICATION]
**Scale/Scope**: [domain-specific, e.g., 10k users, or NEEDS CLARIFICATION]

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [ ] **Spec-Driven Development**: Work originates from an approved specification.
- [ ] **No Manual Coding**: All development work is performed by AI agents.
- [ ] **Stateless Backend**: The backend architecture is fully stateless.
- [ ] **Persistent State**: All conversation state is persisted in the database.
- [ ] **Stateless MCP Tools**: MCP tools are stateless.
- [ ] **Tool-Based Actions**: AI agents act exclusively through MCP tools.
- [ ] **Mandatory Authentication**: All endpoints have authentication.
- [ ] **User Isolation**: User isolation is enforced at every layer.
- [ ] **Allowed Technologies**: Only approved technologies are used.
- [ ] **No Disallowed Technologies**: No disallowed technologies are used.

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
# Web application structure
backend/
├── src/
│   ├── models/
│   ├── services/
│   └── api/
└── tests/

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   └── services/
└── tests/
```

**Structure Decision**: The project follows a standard web application structure with a separate backend and frontend, as per the constitution.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., Exceeding performance budget] | [current need] | [why simpler approach is insufficient] |
| [e.g., Using a non-standard library] | [specific problem] | [why approved libraries are insufficient] |
