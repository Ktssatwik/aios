# AgentOS Architecture

## 1. System Architecture

AgentOS follows an agent-orchestrated, service-backed architecture:

```text
+---------------------------+
|        React Frontend     |
| Chat UI, Logs, History,   |
| Confirmations Dashboard   |
+------------+--------------+
             |
             | REST + WebSocket
             v
+---------------------------+
|       FastAPI Backend     |
| Auth, Command API,        |
| Orchestration Runtime     |
+------------+--------------+
             |
             | command execution context
             v
+---------------------------+
|        Router Agent       |
| Intent Understanding +    |
| Agent Selection           |
+------+---------+----------+
       |         | 
       |         +-----------------------------------+
       v                                             v
+--------------+  +--------------+  +--------------+  +----------------+
| BrowserAgent |  | FileAgent    |  | AppAgent     |  | EmailDraftAgent|
+------+-------+  +------+-------+  +------+-------+  +--------+-------+
       |                 |                 |                     |
       v                 v                 v                     v
+-------------+   +-------------+   +-------------+     +----------------+
| BrowserTool |   | FileTools   |   | AppTools    |     | n8nWebhookTool |
+-------------+   +-------------+   +-------------+     +----------------+
             \            |               |                    /
              \           |               |                   /
               +----------+---------------+------------------+
                                  |
                                  v
                         +------------------+
                         | MySQL Persistence|
                         | commands, logs,  |
                         | drafts, perms    |
                         +------------------+
```

---

## 2. Architectural Layers

## 2.1 Presentation Layer (React)
Responsibilities:
- Command chat interface.
- Real-time execution timeline.
- Command history and status view.
- Confirmation action panel.

Key outputs:
- `POST /command`
- `POST /confirm/{action_id}`
- `POST /cancel/{action_id}`
- `WS /ws/logs/{command_id}`

## 2.2 API Layer (FastAPI)
Responsibilities:
- Request validation and routing.
- Command lifecycle management.
- WebSocket event streaming.
- Permission enforcement and safety checks.

## 2.3 Agent Orchestration Layer
Responsibilities:
- Router Agent chooses specialist agent.
- Specialist agent chooses tool(s) based on context.
- Execution traces emitted as structured events.

## 2.4 Tool Execution Layer
Responsibilities:
- Safe wrappers for browser, file, app launch, and webhook operations.
- Whitelist checks before execution.
- Guardrails for destructive/sensitive actions.

## 2.5 Persistence Layer (MySQL)
Responsibilities:
- Store users, commands, tool calls, agent metadata, permissions, drafts, memory.
- Support audit trail and historical debugging.

---

## 3. Runtime Flow

1. User enters natural language command in UI.
2. Frontend calls `POST /command`.
3. Backend creates command record with `received` status.
4. Router Agent classifies intent and picks specialist agent.
5. Specialist agent selects safe tool call(s).
6. Tool execution events stream over WebSocket.
7. Tool call logs and command status updates persist in MySQL.
8. If action requires confirmation, command enters `pending_confirmation`.
9. User confirms/cancels through API.
10. Final status returned and displayed.

---

## 4. Safety Architecture

## 4.1 Guardrail Controls
- Tool allowlist.
- App path allowlist.
- Deny dangerous shell operations.
- Deny file deletion without explicit confirmation.
- Deny email sending without explicit confirmation.

## 4.2 Permission Controls
- User-to-action permission mapping.
- Permission check before each tool invocation.
- Unauthorized attempts logged in `tool_calls`/security logs.

## 4.3 Control Interfaces
- `POST /confirm/{action_id}` for allowed sensitive actions.
- `POST /cancel/{action_id}` as emergency stop/cancel.

---

## 5. File Structure (Recommended)

```text
aios/
├─ backend/
│  ├─ app/
│  │  ├─ main.py
│  │  ├─ core/
│  │  │  ├─ config.py
│  │  │  ├─ security.py
│  │  │  ├─ logging.py
│  │  │  └─ constants.py
│  │  ├─ api/
│  │  │  ├─ deps.py
│  │  │  ├─ v1/
│  │  │  │  ├─ command_routes.py
│  │  │  │  ├─ agent_routes.py
│  │  │  │  ├─ log_routes.py
│  │  │  │  ├─ confirmation_routes.py
│  │  │  │  └─ websocket_routes.py
│  │  ├─ schemas/
│  │  │  ├─ command.py
│  │  │  ├─ agent.py
│  │  │  ├─ log.py
│  │  │  ├─ confirmation.py
│  │  │  └─ email.py
│  │  ├─ db/
│  │  │  ├─ session.py
│  │  │  ├─ base.py
│  │  │  ├─ models/
│  │  │  │  ├─ user.py
│  │  │  │  ├─ agent.py
│  │  │  │  ├─ command.py
│  │  │  │  ├─ tool_call.py
│  │  │  │  ├─ permission.py
│  │  │  │  ├─ email_draft.py
│  │  │  │  └─ memory.py
│  │  │  └─ repositories/
│  │  │     ├─ command_repo.py
│  │  │     ├─ tool_call_repo.py
│  │  │     ├─ permission_repo.py
│  │  │     └─ email_repo.py
│  │  ├─ services/
│  │  │  ├─ command_service.py
│  │  │  ├─ orchestration_service.py
│  │  │  ├─ websocket_service.py
│  │  │  ├─ permission_service.py
│  │  │  ├─ confirmation_service.py
│  │  │  └─ n8n_service.py
│  │  ├─ agents/
│  │  │  ├─ router_agent.py
│  │  │  ├─ browser_agent.py
│  │  │  ├─ file_agent.py
│  │  │  ├─ app_agent.py
│  │  │  ├─ email_agent.py
│  │  │  ├─ research_agent.py
│  │  │  ├─ prompts/
│  │  │  │  ├─ router_prompt.txt
│  │  │  │  ├─ browser_prompt.txt
│  │  │  │  └─ email_prompt.txt
│  │  │  └─ graph/
│  │  │     ├─ state.py
│  │  │     ├─ nodes.py
│  │  │     └─ workflow.py
│  │  ├─ tools/
│  │  │  ├─ browser_tools.py
│  │  │  ├─ file_tools.py
│  │  │  ├─ app_tools.py
│  │  │  ├─ email_tools.py
│  │  │  ├─ research_tools.py
│  │  │  └─ tool_registry.py
│  │  ├─ middleware/
│  │  │  ├─ request_id.py
│  │  │  └─ error_handler.py
│  │  └─ utils/
│  │     ├─ time_utils.py
│  │     └─ path_utils.py
│  ├─ alembic/
│  │  ├─ versions/
│  │  └─ env.py
│  ├─ tests/
│  │  ├─ unit/
│  │  │  ├─ test_router_agent.py
│  │  │  ├─ test_permissions.py
│  │  │  └─ test_tools.py
│  │  ├─ integration/
│  │  │  ├─ test_command_flow.py
│  │  │  └─ test_email_confirmation_flow.py
│  │  └─ conftest.py
│  ├─ requirements.txt
│  └─ .env.example
│
├─ frontend/
│  ├─ src/
│  │  ├─ main.jsx
│  │  ├─ App.jsx
│  │  ├─ assets/
│  │  ├─ styles/
│  │  │  ├─ variables.css
│  │  │  ├─ layout.css
│  │  │  └─ components.css
│  │  ├─ pages/
│  │  │  ├─ DashboardPage.jsx
│  │  │  └─ CommandDetailPage.jsx
│  │  ├─ components/
│  │  │  ├─ chat/
│  │  │  │  ├─ ChatInput.jsx
│  │  │  │  ├─ ChatMessageList.jsx
│  │  │  │  └─ CommandComposer.jsx
│  │  │  ├─ logs/
│  │  │  │  ├─ ExecutionTimeline.jsx
│  │  │  │  └─ LogRow.jsx
│  │  │  ├─ history/
│  │  │  │  ├─ CommandHistoryPanel.jsx
│  │  │  │  └─ CommandHistoryItem.jsx
│  │  │  ├─ confirmation/
│  │  │  │  ├─ PendingActionsPanel.jsx
│  │  │  │  └─ ConfirmationDialog.jsx
│  │  │  └─ shared/
│  │  │     ├─ StatusBadge.jsx
│  │  │     ├─ AgentTag.jsx
│  │  │     └─ EmptyState.jsx
│  │  ├─ services/
│  │  │  ├─ apiClient.js
│  │  │  ├─ commandApi.js
│  │  │  ├─ websocketClient.js
│  │  │  └─ confirmationApi.js
│  │  ├─ hooks/
│  │  │  ├─ useCommandExecution.js
│  │  │  ├─ useCommandHistory.js
│  │  │  └─ useWebSocketLogs.js
│  │  ├─ store/
│  │  │  ├─ commandStore.js
│  │  │  └─ uiStore.js
│  │  └─ utils/
│  │     ├─ formatters.js
│  │     └─ statusMap.js
│  ├─ public/
│  ├─ package.json
│  └─ .env.example
│
├─ infra/
│  ├─ mysql/
│  │  └─ init.sql
│  ├─ n8n/
│  │  ├─ webhook_payload_examples.json
│  │  └─ flow_export.json
│  ├─ docker/
│  │  ├─ Dockerfile.backend
│  │  ├─ Dockerfile.frontend
│  │  └─ docker-compose.yml
│  └─ scripts/
│     ├─ run_backend.ps1
│     ├─ run_frontend.ps1
│     └─ dev_bootstrap.ps1
│
├─ docs/
│  ├─ project_description.md
│  ├─ pipeline.md
│  ├─ architecture.md
│  ├─ api_contracts.md
│  ├─ safety_policy.md
│  ├─ test_plan.md
│  └─ demo_script.md
│
├─ .gitignore
├─ README.md
└─ LICENSE
```

---

## 6. MVP-Focused Minimal Structure

If you want to start lean and expand later, begin with:

```text
aios/
├─ backend/app/{main.py,api/,agents/,tools/,db/,services/}
├─ backend/alembic/
├─ frontend/src/{pages/,components/,services/,hooks/}
├─ infra/mysql/init.sql
├─ docs/{project_description.md,pipeline.md,architecture.md}
└─ README.md
```

This minimal structure is enough to build the first end-to-end MVP.

---

## 7. Architecture Decisions (Initial)

1. Use FastAPI as orchestration runtime (REST + WebSocket).
2. Keep Router Agent separate from specialist agent logic.
3. Keep tool wrappers isolated under `backend/app/tools` for safety auditing.
4. Persist every command and tool call for complete observability.
5. Apply confirmation checks at service layer, not only UI.

---

## 8. Scalability Path (Post-MVP)

1. Add async task queue (Celery/RQ) for long-running jobs.
2. Move from local memory context to vector memory for richer continuity.
3. Add plugin-like tool registration with policy metadata.
4. Add OAuth/user auth for multi-user environment.
5. Add desktop-specific adapters (Windows/Linux/Mac abstraction).

---

## 9. Summary

This architecture provides:
- clear separation of responsibilities,
- safe and observable automation,
- an implementation map from MVP to full system,
- and a file structure that supports clean scaling.
