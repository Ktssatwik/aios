# AgentOS Implementation Pipeline

## 1. Purpose of This Pipeline

This document defines a detailed, execution-ready implementation pipeline for building AgentOS from idea to demo-ready final-year project.

It translates the project vision into practical delivery phases with:
- objectives
- engineering tasks
- architecture checkpoints
- testing criteria
- safety checks
- demo/readiness gates

This pipeline is designed to reduce risk, prevent integration chaos, and ensure each phase produces a verifiable result.

---

## 2. Delivery Strategy

### 2.1 Approach
- Build **vertical slices** first (end-to-end flow), then deepen capabilities.
- Prioritize **MVP stability** before advanced features.
- Keep **human-in-the-loop** for risky actions from day one.
- Maintain **traceability** using DB logs and command statuses.

### 2.2 Engineering Principles
1. Every phase must produce a working artifact.
2. No unsafe automation enters main branch.
3. Every tool call must be observable (live + persisted logs).
4. Every new capability includes at least baseline test coverage.

### 2.3 Execution Rhythm
- Each phase ends with:
  - code freeze snapshot
  - smoke test checklist
  - short demo scenario
  - known limitations list

---

## 3. Phase Overview (Roadmap)

1. Phase 0: Project Foundation and Standards
2. Phase 1: Core Backend and Database Setup
3. Phase 2: React Dashboard and Chat Base UI
4. Phase 3: Command Lifecycle + Logging Backbone
5. Phase 4: Router Agent (Intent -> Agent Selection)
6. Phase 5: MVP Specialist Agents (Browser, File/App, Email Draft)
7. Phase 6: Real-Time WebSocket Execution Timeline
8. Phase 7: Confirmation, Cancel, and Safety Guardrails
9. Phase 8: n8n Webhook Integration (Email send workflow)
10. Phase 9: Permissions and Access Control Layer
11. Phase 10: Reliability, Error Recovery, and Observability
12. Phase 11: QA, Performance, Security Hardening
13. Phase 12: Final Demo, Documentation, and Submission Pack

---

## 4. Detailed Phases

## Phase 0: Project Foundation and Standards

### Objective
Establish repository structure, coding standards, and team workflow to avoid rework.

### Tasks
1. Create monorepo folders:
   - `backend/`
   - `frontend/`
   - `infra/`
   - `docs/`
2. Define dependency management:
   - Python virtual env + `requirements.txt`
   - React package manager (`npm` or `pnpm`)
3. Set lint/format tools:
   - Python: `black`, `isort`, `flake8`
   - JS/TS: `eslint`, `prettier`
4. Add environment templates:
   - `.env.example` for backend/frontend
5. Define branch strategy:
   - `main`, `dev`, feature branches
6. Add initial README with run instructions.

### Deliverables
- Consistent project skeleton.
- Reproducible local setup.

### Exit Criteria
- Any developer can run backend + frontend boilerplate locally in <15 minutes.

---

## Phase 1: Core Backend and Database Setup

### Objective
Create FastAPI base app with MySQL connectivity and foundational models.

### Tasks
1. Bootstrap FastAPI app:
   - app startup/shutdown
   - health endpoint (`GET /health`)
2. Setup MySQL integration (SQLAlchemy + Alembic).
3. Define DB schema for MVP-relevant tables first:
   - `users`
   - `agents`
   - `commands`
   - `tool_calls`
   - `email_drafts`
   - `permissions`
   - `memory` (minimal structure)
4. Add migration scripts.
5. Implement repository/service layer pattern.
6. Add structured logging config.

### Deliverables
- Running FastAPI service with DB migrations.
- CRUD-ready data layer.

### Exit Criteria
- `alembic upgrade head` creates all tables.
- Health endpoint and DB connectivity confirmed.

---

## Phase 2: React Dashboard and Chat Base UI

### Objective
Create modern frontend shell with chat UX and command history scaffolding.

### Tasks
1. Setup React app with routing/layout.
2. Build dashboard sections:
   - chat panel
   - execution log panel
   - command history panel
   - pending confirmations panel
3. Create reusable UI components:
   - command card
   - status chip
   - timeline/log row
4. Integrate API service layer for REST calls.
5. Add loading/error/empty states.

### Deliverables
- Interactive UI shell connected to mock/static data.

### Exit Criteria
- User can submit input, view placeholder timeline and history UI.

---

## Phase 3: Command Lifecycle + Logging Backbone

### Objective
Implement end-to-end command persistence and status transitions.

### Tasks
1. Implement `POST /command` endpoint.
2. Define command lifecycle states:
   - received, routing, executing, pending_confirmation, completed, failed, cancelled
3. Persist command at creation.
4. Create tool-call logging interface.
5. Implement endpoints:
   - `GET /commands`
   - `GET /commands/{id}`
   - `GET /logs/{command_id}`
6. Add correlation IDs for traceability.

### Deliverables
- Backend supports command registration + status updates + logs.

### Exit Criteria
- Command can be created and status can transition in DB with visible API output.

---

## Phase 4: Router Agent (Intent -> Agent Selection)

### Objective
Implement an LLM-backed routing agent using LangChain/LangGraph.

### Tasks
1. Define Router Agent contract:
   - input: natural language command + context
   - output: target agent + confidence + rationale
2. Build routing prompt/system rules.
3. Add fallback strategy if confidence is low.
4. Add route decision logging to DB.
5. Register supported agents dynamically from `agents` table/config.
6. Add regression test commands for classification accuracy.

### Deliverables
- Functional Router Agent selecting browser/file/app/email routes.

### Exit Criteria
- Routing success on curated intent test set (target >=85% for MVP command set).

---

## Phase 5: MVP Specialist Agents

### Objective
Deliver Browser, File/App, and Email Draft agents with usable tools.

### 5A. Browser Agent
#### Tasks
1. Implement tools:
   - `open_browser`
   - `open_url`
   - `search_google`
2. Optional summarization path for URLs.
3. Ensure all calls are logged as `tool_calls`.

#### Exit Criteria
- Command like "open chrome and search X" executes reliably.

### 5B. File/App Agent
#### Tasks
1. Implement file tools:
   - open folder
   - search files
   - create notes file
2. Implement app tools:
   - open Chrome/VS Code/Notepad/Terminal
3. Enforce path and executable whitelist.

#### Exit Criteria
- Folder/app commands work only within safe whitelist rules.

### 5C. Email Draft Agent
#### Tasks
1. Prompt template for subject/body generation.
2. Save draft into `email_drafts` table.
3. Mark action as `pending_confirmation` for send workflow.

#### Exit Criteria
- "write email" command produces draft and blocks send until confirmation.

---

## Phase 6: Real-Time WebSocket Execution Timeline

### Objective
Stream live command progress to frontend.

### Tasks
1. Implement `WS /ws/logs/{command_id}`.
2. Create event schema:
   - timestamp
   - event_type
   - agent
   - tool
   - message
   - status
3. Emit events on:
   - route selected
   - tool start
   - tool end
   - confirmation required
   - completion/failure
4. Connect frontend timeline to WebSocket stream.

### Deliverables
- Live execution timeline synchronized with backend actions.

### Exit Criteria
- User sees step-by-step updates without refresh.

---

## Phase 7: Confirmation, Cancel, and Safety Guardrails

### Objective
Implement safe automation behavior and user-controlled checkpoints.

### Tasks
1. Add sensitive action policy map.
2. Implement APIs:
   - `POST /confirm/{action_id}`
   - `POST /cancel/{action_id}`
3. Add emergency stop behavior:
   - command status -> cancelled
   - halt pending operations
4. Add guardrails:
   - block dangerous shell patterns
   - block non-whitelisted app launches
   - block file delete without confirmation
5. Log denied actions with reason.

### Deliverables
- Full confirmation/cancellation flow with audit logs.

### Exit Criteria
- Sensitive flows are impossible to complete without explicit confirmation.

---

## Phase 8: n8n Webhook Integration

### Objective
Connect backend actions to n8n workflows for external execution.

### Tasks
1. Define webhook client service.
2. Build payload contracts for email actions.
3. On confirmation, trigger n8n webhook and capture response.
4. Update command/draft statuses based on webhook result.
5. Handle webhook timeouts/retries/failures.

### Deliverables
- Confirmed email workflow through n8n.

### Exit Criteria
- Confirmed draft leads to successful n8n call and final UI status update.

---

## Phase 9: Permissions and Access Control

### Objective
Ensure per-user operation boundaries.

### Tasks
1. Define permission matrix by:
   - agent
   - tool
   - action category
2. Implement permission middleware/check service.
3. Deny unauthorized actions gracefully.
4. Add admin seed permissions for test users.

### Deliverables
- User-specific permission enforcement integrated in execution path.

### Exit Criteria
- Same command behaves differently for users with different permissions.

---

## Phase 10: Reliability, Error Recovery, and Observability

### Objective
Make system resilient and diagnosable.

### Tasks
1. Standardize error model (codes + messages).
2. Add retry strategy for transient failures (webhooks/network).
3. Add timeout controls for tool execution.
4. Add log enrichment:
   - request id
   - user id
   - command id
5. Add basic metrics:
   - command success rate
   - avg execution time
   - agent route distribution

### Deliverables
- Stable and debuggable runtime behavior.

### Exit Criteria
- Failure scenarios result in controlled status transitions and actionable logs.

---

## Phase 11: QA, Performance, Security Hardening

### Objective
Validate production-like behavior for final evaluation/demo.

### Tasks
1. Unit tests:
   - routing logic
   - tool wrappers
   - permission checks
2. Integration tests:
   - command -> routing -> agent -> log -> completion
3. UI tests:
   - command submit
   - live log stream rendering
   - confirmation actions
4. Performance checks:
   - command latency profiling
   - WebSocket load sanity
5. Security checks:
   - input validation
   - prompt injection safeguards
   - path traversal prevention

### Deliverables
- Test report and hardening checklist.

### Exit Criteria
- Critical path tests pass and high-risk vulnerabilities addressed.

---

## Phase 12: Final Demo, Documentation, and Submission Pack

### Objective
Prepare polished final-year project presentation and handover.

### Tasks
1. Create final architecture diagrams.
2. Prepare demo scripts (5-7 realistic command scenarios).
3. Write complete docs:
   - setup guide
   - API reference
   - agent behavior guide
   - safety/limitations
4. Add screenshots + optional screen recording.
5. Create viva Q&A notes:
   - why agentic design
   - safety architecture
   - scalability approach

### Deliverables
- Submission-ready package with reproducible demo.

### Exit Criteria
- Independent reviewer can run the system and execute demo scenarios.

---

## 5. Cross-Cutting Tracks (Run Across Multiple Phases)

## 5.1 Documentation Track
- Keep architecture and API docs updated every phase.
- Record design decisions (ADR style) when tradeoffs occur.

## 5.2 Testing Track
- Add tests alongside features, not after all coding is done.
- Maintain smoke tests for core command flows.

## 5.3 Security Track
- Reassess attack surfaces whenever new tool is added.
- Never bypass confirmation for sensitive workflows.

## 5.4 UX Track
- Keep logs understandable to non-technical user.
- Show actionable error messages instead of internal stack traces.

---

## 6. Dependency Map

1. Phase 0 is prerequisite for all.
2. Phase 1 is prerequisite for Phases 3-10.
3. Phase 2 should complete before full Phase 6 integration.
4. Phase 3 must complete before Router/Agents can be meaningfully tested.
5. Phase 4 must complete before Phase 5 behaviors are end-to-end.
6. Phase 7 safety layer should run before Phase 8 webhook send flow goes live.
7. Phase 11 begins only after MVP flows are stable.

---

## 7. Risk Register and Mitigation

## Risk 1: Agent misrouting
- Mitigation: confidence threshold + fallback + route test dataset.

## Risk 2: Unsafe command execution
- Mitigation: strict tool/app whitelist, deny-by-default permission checks.

## Risk 3: Unclear execution logs
- Mitigation: structured event schema and UX labels.

## Risk 4: n8n/network failure
- Mitigation: retry with backoff + failure status + user-visible reason.

## Risk 5: OS-level automation inconsistency
- Mitigation: prefer deterministic APIs (`webbrowser`, known app paths) before GUI automation.

## Risk 6: Demo-time instability
- Mitigation: scripted demo scenarios and pre-validated environment checklist.

---

## 8. Definition of Done (MVP)

MVP is complete when all conditions are true:
1. User submits command from React chat.
2. FastAPI receives and stores command.
3. Router selects correct MVP agent.
4. Selected agent executes approved tool(s).
5. Tool calls and statuses are stored in MySQL.
6. Live logs stream in UI via WebSocket.
7. Email draft flow stores draft and waits for confirmation.
8. Confirm action triggers n8n webhook and updates final status.
9. Cancel action cleanly halts pending command.
10. Permission checks prevent unauthorized execution.

---

## 9. Suggested Timeline (Example 10-12 Week Plan)

1. Week 1: Phase 0 + Phase 1
2. Week 2: Phase 2 + Phase 3
3. Week 3: Phase 4
4. Week 4-5: Phase 5
5. Week 6: Phase 6
6. Week 7: Phase 7
7. Week 8: Phase 8
8. Week 9: Phase 9
9. Week 10: Phase 10
10. Week 11: Phase 11
11. Week 12: Phase 12 + final polishing

---

## 10. Immediate Next Execution Steps

1. Implement Phase 0 repository skeleton and tooling.
2. Build Phase 1 backend + MySQL migration baseline.
3. Build Phase 2 frontend shell while backend APIs stabilize.
4. Start Phase 3 command lifecycle as first end-to-end backbone.

This sequence creates the fastest path to a demonstrable MVP.
