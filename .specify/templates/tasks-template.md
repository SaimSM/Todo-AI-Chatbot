---

description: "Task list template for feature implementation"
---

# Tasks: [FEATURE NAME]

**Input**: Design documents from `/specs/[###-feature-name]/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `frontend/src/`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure (`backend/`, `frontend/`) per implementation plan
- [ ] T002 Initialize Python project in `backend/` with FastAPI, SQLModel, and other dependencies
- [ ] T003 Initialize frontend project in `frontend/` with OpenAI ChatKit
- [ ] T004 [P] Configure linting and formatting tools for both backend and frontend

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T005 Setup database connection and SQLModel base classes in `backend/src/database.py`
- [ ] T006 [P] Implement authentication framework using Better Auth with JWT in `backend/src/auth/`
- [ ] T007 [P] Setup API routing and middleware structure in `backend/src/main.py`
- [ ] T008 Create base models/entities that all stories depend on in `backend/src/models/`
- [ ] T009 Configure error handling and logging infrastructure
- [ ] T010 Setup environment configuration management (`.env` files)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - [Title] (Priority: P1) 🎯 MVP

**Goal**: [Brief description of what this story delivers]

**Independent Test**: [How to verify this story works on its own]

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T011 [P] [US1] API test for [endpoint] in `backend/tests/test_[name].py`
- [ ] T012 [P] [US1] Frontend component test for [component] in `frontend/tests/`

### Implementation for User Story 1

- [ ] T013 [P] [US1] Create [Entity1] model in `backend/src/models/[entity1].py`
- [ ] T014 [US1] Implement [Service] in `backend/src/services/[service].py`
- [ ] T015 [US1] Implement API endpoint in `backend/src/api/[endpoint].py`
- [ ] T016 [P] [US1] Create frontend component in `frontend/src/components/[component].js`
- [ ] T017 [US1] Add validation and error handling
- [ ] T018 [US1] Add logging for user story 1 operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
[Add more user story phases as needed, following the same pattern]
---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
