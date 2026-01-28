---
id: 4
title: Implement AI-Powered Todo Chatbot Phase III
stage: green
date: 2026-01-28
surface: agent
model: Gemini
feature: 001-ai-todo-chatbot
branch: 001-ai-todo-chatbot
user: null
command: /sp.implement
labels: [implement, green, feature]
links:
  spec: specs/001-ai-todo-chatbot/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - backend/src/models/todo.py
 - backend/src/services/todo_service.py
 - backend/src/mcp_tools/todo_tools.py
 - backend/src/agent/core.py
 - backend/src/api/chat.py
 - frontend/src/components/ChatWindow.js
 - frontend/src/services/chat_api.js
 - backend/src/models/conversation.py
 - backend/src/models/message.py
 - backend/src/services/conversation_service.py
 - backend/src/exceptions/api_exceptions.py
 - backend/src/main.py
 - backend/src/config/settings.py
 - backend/src/config/logging.py
 - backend/src/database.py
 - backend/src/auth/jwt.py
 - backend/src/auth/dependencies.py
 - backend/src/api/auth.py
 - backend/tests/conftest.py
 - backend/tests/test_auth.py
 - backend/tests/test_database.py
 - backend/tests/test_agent.py
 - backend/tests/test_todo_service.py
 - backend/tests/test_conversation_service.py
 - backend/tests/test_api_chat.py
 - frontend/tests/setupTests.js
 - frontend/tests/App.test.js
 - frontend/tests/components/ChatWindow.test.js
 - .gitignore
 - .dockerignore
 - .prettierignore
 - .eslintignore
 - frontend/package.json
 - frontend/.prettierrc.js
 - frontend/eslint.config.js
 - frontend/.eslintrc.js
 - specs/001-ai-todo-chatbot/quickstart.md
tests:
 - backend/tests/test_auth.py
 - backend/tests/test_database.py
 - backend/tests/test_agent.py
 - backend/tests/test_todo_service.py
 - backend/tests/test_conversation_service.py
 - backend/tests/test_api_chat.py
 - frontend/tests/App.test.js
 - frontend/tests/components/ChatWindow.test.js
---

## Prompt

Implement the entire Phase III of the project strictly according to Spec-Kit Plus specifications.

Scope:
- Implement all Phase III requirements end-to-end
- Follow the Agentic Dev Stack workflow implicitly
- Read and honor ALL relevant specs, plans, and architecture documents

Mandatory Rules:
- Spec-driven development only
- No manual coding by the user
- No assumptions beyond written specifications
- If ambiguity or missing requirements are discovered, update the relevant spec before continuing

Architecture Rules:
- Backend must be fully stateless
- Conversation state must persist in the database
- MCP tools must be stateless and operate only through database access
- AI agent must never directly access the database
- All task-related actions must be performed via MCP tools

AI & MCP Rules:
- Use OpenAI Agents SDK for all AI logic
- Build an MCP server using the Official MCP SDK
- Expose MCP tools for:
  - add_task
  - list_tasks
  - update_task
  - complete_task
  - delete_task
- Tool schemas and behavior must match MCP specifications exactly
- Agent must select and invoke tools based on natural language intent

Chat API Rules:
- Implement POST /api/{user_id}/chat
- Require JWT authentication on every request
- Validate that JWT subject matches user_id in the request path
- Load conversation history from the database for every request
- Persist user messages before agent execution
- Persist assistant responses and tool calls after execution
- Return conversation_id, assistant response, and tool invocation metadata

Database Rules:
- Persist tasks, conversations, and messages using SQLModel
- Enforce strict user isolation at the database query level
- Support resuming conversations after server restart

Frontend Rules:
- Implement ChatKit-based conversational UI
- Authenticate requests using Better Auth JWT tokens
- Pass conversation_id correctly to maintain chat continuity
- Display confirmations, tool outcomes, and errors clearly

Security & Correctness:
- Reject unauthenticated requests with 401
- Reject user mismatches with 403
- Handle missing tasks and invalid operations gracefully
- Do not leak data across users

Boundaries:
- Do not implement future phases
- Do not add extra features beyond Phase III
- Do not store any state in memory between requests
- Do not bypass MCP tools for task operations

Output Expectations:
- Fully working AI-powered chatbot for todo management
- MCP-driven tool execution
- Stateless, scalable backend
- Code consistent with all specs and architectural constraints
- Ready for demo and judge review

## Response snapshot

Implemented all tasks defined in specs/001-ai-todo-chatbot/tasks.md for Phase III of the AI-Powered Todo Chatbot project. This included setting up project structure, initializing backend and frontend, configuring development tools, implementing core backend components (database, authentication, models, services, MCP tools, AI agent, chat API), implementing basic frontend components, creating placeholder test files, and updating the quickstart guide.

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
