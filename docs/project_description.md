# AgentOS - Project Description

## 1. Project Overview

**AgentOS** is a multi-agent AI desktop automation system that allows users to execute desktop and web tasks using natural language commands.

Instead of users manually opening applications, searching the web, creating notes, drafting emails, or managing workflows, AgentOS interprets intent, routes the task to the correct agent, executes approved tools safely, and shows all actions transparently in the UI.

### Example User Commands
- "Open Chrome and search LangChain agents"
- "Open my projects folder"
- "Open VS Code in my AI project"
- "Write an email to Rahul about tomorrow's meeting"
- "Search this topic and save notes"

---

## 2. Problem Statement

Most desktop assistants are either:
- too rigid (rule-based command matching), or
- too opaque (users cannot see what happened), or
- unsafe (no permission boundaries), or
- not integrated with real workflows (email/calendar/cloud).

AgentOS solves this by combining:
- **Agentic decision-making** (LLM chooses tools/agent based on intent),
- **Safety controls** (whitelists + confirmations + permissions),
- **Execution transparency** (live logs + history), and
- **Extensibility** (n8n webhook workflows for external automation).

---

## 3. Vision and Goals

### Primary Goal
Build an AI-powered desktop automation platform where natural language commands can be translated into safe, explainable, multi-step actions.

### Key Goals
1. Support multi-agent orchestration with clear separation of responsibilities.
2. Keep humans in the loop for sensitive operations.
3. Provide real-time execution visibility in a modern dashboard.
4. Persist full activity logs for auditability and debugging.
5. Integrate external workflow automations via n8n.

### Non-Goals (Initial Phase)
- Fully autonomous unrestricted OS control.
- Hidden background execution without logs.
- Direct email sending without user confirmation.

---

## 4. Core Principles

1. **Agentic, not purely rule-based**
   - Router and specialist agents should reason about intent and select tools.
2. **Safety-first automation**
   - Restrict tools and apps using allowlists/whitelists.
3. **Explainability**
   - Every command should show selected agent, tool calls, and outcomes.
4. **Human confirmation for risk**
   - Email sending and file deletion require explicit confirmation.
5. **Extensible architecture**
   - Add new tools/agents/workflows without breaking the core.

---

## 5. High-Level Architecture

```text
React UI
   |
   v
FastAPI Backend
   |
   v
Router Agent (LangChain/LangGraph)
   |
   +--> Browser Agent --> Browser tools
   +--> File Agent    --> File tools
   +--> App Agent     --> App launch tools
   +--> Email Agent   --> Draft + n8n webhook
   +--> Research Agent--> Search + summarize + notes
```

### Data/Control Flow
1. User sends command from React chat.
2. FastAPI creates command record and starts execution.
3. Router Agent identifies intent and selects specialist agent.
4. Specialist agent chooses/executes safe tool calls.
5. Logs stream via WebSocket to UI in real time.
6. Results + logs + status persist in MySQL.
7. If sensitive action: mark as `pending_confirmation`.
8. User confirms/cancels action via API.

---

## 6. Technology Stack

- **Frontend:** React
- **Backend:** FastAPI (Python)
- **Language:** Python
- **Database:** MySQL
- **Agent Framework:** LangChain / LangGraph
- **Desktop Automation Tools:** `subprocess`, `os`, `webbrowser`, Playwright, `pyautogui`
- **Workflow Orchestration:** n8n webhooks (email/calendar/cloud)
- **Realtime Transport:** WebSocket

---

## 7. Agent Design

## 7.1 Router Agent
**Responsibilities**
- Parse user command intent.
- Decide target specialist agent.
- Route context + constraints.

**Possible Output**
- `agent_name`: browser | file | app | email | research
- `reasoning_summary`
- `required_confirmation`: true/false

## 7.2 Browser Agent
**Capabilities**
- Open browser.
- Open URL.
- Google search query.
- Optional webpage summary.

## 7.3 File Agent
**Capabilities**
- Open folders.
- Search files by name/pattern.
- Create note files.
- Save generated content.

## 7.4 App Agent
**Capabilities**
- Open approved desktop apps (Chrome, VS Code, Notepad, Terminal).
- Launch only via whitelisted executable paths.

## 7.5 Email Agent
**Capabilities**
- Generate subject/body drafts from instruction.
- Save draft in DB.
- Trigger n8n webhook only after confirmation.

## 7.6 Research Agent
**Capabilities**
- Search a topic.
- Summarize findings.
- Store notes through File Agent.

---

## 8. MVP Scope (First Working Version)

### In Scope
1. Router Agent
2. Browser Agent
3. File/App Agent (combined or separate modules)
4. Email Draft Agent
5. React chat UI with live logs
6. FastAPI backend with REST + WebSocket
7. MySQL logging
8. Confirmation flow for email send

### Out of Scope (MVP)
- Advanced memory retrieval strategies.
- Full research summarization pipeline with deep browsing.
- Complex role-based multi-tenant enterprise auth.

---

## 9. Safety and Permission Layer

### Safety Controls
1. **Tool Whitelist**
   - Only pre-approved tools can execute.
2. **App Whitelist**
   - Only explicit executable paths can launch.
3. **Command Guardrails**
   - Block arbitrary shell execution.
   - Reject dangerous keywords/operations.
4. **Destructive Action Confirmation**
   - File deletions require explicit confirmation.
5. **Email Confirmation**
   - No direct send from Email Agent.
   - Send only through confirmed n8n action.
6. **Emergency Stop**
   - Cancel in-progress command safely.

### Permission Model
- User-level permission records define allowed agents/tools/actions.
- Permission checks run before each tool call.
- Denied actions are logged with reason.

---

## 10. Database Design (MySQL)

## Core Tables
1. `users`
2. `commands`
3. `tool_calls`
4. `agents`
5. `permissions`
6. `email_drafts`
7. `memory`

## Suggested Relationships
- `commands.user_id -> users.id`
- `commands.agent_id -> agents.id`
- `tool_calls.command_id -> commands.id`
- `tool_calls.agent_id -> agents.id`
- `permissions.user_id -> users.id`
- `email_drafts.command_id -> commands.id`
- `memory.user_id -> users.id`

## Key Command Status Values
- `received`
- `routing`
- `executing`
- `pending_confirmation`
- `completed`
- `failed`
- `cancelled`

---

## 11. Backend API Requirements

### REST Endpoints
- `POST /command` : submit natural language command.
- `GET /commands` : list command history.
- `GET /commands/{id}` : get command details.
- `POST /confirm/{action_id}` : confirm pending sensitive action.
- `POST /cancel/{action_id}` : cancel pending or active action.
- `GET /agents` : list available agents.
- `GET /logs/{command_id}` : fetch execution logs.

### Realtime Endpoint
- `WS /ws/logs/{command_id}` : stream execution logs live.

### API Response Expectations
- Selected agent name
- Execution steps
- Final output/result
- Pending confirmation details (if any)

---

## 12. Frontend Requirements (React)

### Core UI Modules
1. Chat input/output panel
2. Agent selection/result card (auto-selected by Router)
3. Step-by-step execution timeline/log stream
4. Final result panel
5. Command history sidebar/table
6. Pending confirmations panel

### UX Requirements
- Modern dashboard layout
- Clear command statuses and timestamps
- Action buttons: Confirm / Cancel
- Error and safety messages visible to user

---

## 13. Example Execution Flows

## 13.1 Browser Flow
**User:** "Open Chrome and search best LangChain projects"
1. UI sends command to backend.
2. Router selects Browser Agent.
3. Browser Agent invokes `search_google` tool.
4. Browser opens search results.
5. Logs are streamed and stored.
6. UI shows completion status.

## 13.2 Email Draft Flow
**User:** "Write an email to Rahul about tomorrow's meeting"
1. Router selects Email Agent.
2. Email Agent generates subject + body.
3. Draft stored in `email_drafts`.
4. Command status -> `pending_confirmation`.
5. UI asks user to confirm sending.
6. On confirmation, backend calls n8n webhook.
7. n8n sends email or creates Gmail draft.
8. Final status returned and logged.

---

## 14. Logging and Observability

Each execution should capture:
- command text
- selected agent
- tool name
- tool input/output summary
- execution timestamp
- success/failure
- permission checks
- confirmation events

Logging must be available:
- in real time (WebSocket), and
- in history (MySQL + REST).

---

## 15. n8n Integration Model

### Pattern
FastAPI posts JSON payload to n8n webhook for external actions.

### Example Use Cases
- Send email
- Create calendar event
- Save docs to cloud

### Safety
- n8n trigger calls only after confirmation for sensitive workflows.

---

## 16. Suggested Project Milestones

1. **Milestone 1: Foundation**
   - Repo structure, DB connection, basic FastAPI + React bootstrapping.
2. **Milestone 2: Command Pipeline**
   - `/command` endpoint + Router Agent + command logging.
3. **Milestone 3: MVP Agents**
   - Browser, File/App, Email Draft agent integrations.
4. **Milestone 4: Realtime UX**
   - WebSocket logs + frontend timeline.
5. **Milestone 5: Confirmation + Safety**
   - Permission checks, confirm/cancel, whitelist guardrails.
6. **Milestone 6: n8n Workflow Hook**
   - Confirmed email send webhook.

---

## 17. Success Criteria

AgentOS MVP is successful if:
1. User can submit natural-language commands from UI.
2. Router correctly picks specialist agent for common tasks.
3. Tools execute safely with whitelist constraints.
4. Logs stream in real time and persist in MySQL.
5. Email actions require confirmation before webhook execution.
6. Command history and details are accessible in UI.

---

## 18. Summary

AgentOS is designed as a safe, explainable, and extensible multi-agent desktop automation platform. The MVP focuses on end-to-end command execution with router-based orchestration, practical desktop/browser/email draft automation, live visibility, and strong safety controls.

This document is the base specification for implementation.
