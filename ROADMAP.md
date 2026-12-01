# VidyaSetu AI — Implementation Roadmap

This roadmap breaks **VidyaSetu AI** (the School ERP + AI platform) into structured, incremental stages so we build a rock-solid foundation first and layer AI, RAG, LangGraph, and MCP cleanly on top.

---

## Phase 0: Architecture & Setup Decisions (Before Writing Feature Code)
**Goal:** Lock down the core stack, database design, and project conventions.
- [x] Finalize project name (**VidyaSetu AI**) and update `PROJECT_CONTEXT.md`
- [ ] Finalize database setup:
  - *Recommended:* **PostgreSQL (with `pgvector`)** or **MongoDB + Qdrant/Chroma** (see advice in assistant response)
- [ ] Set up `/backend` with **Python + FastAPI** (`pyproject.toml` / `requirements.txt`, virtual environment, `.env.example`, structured folders: `app/api`, `app/core`, `app/models`, `app/services`, `app/ai`)
- [ ] Configure CORS and API client helper in `/frontend` (Next.js JS)
- [ ] Set up clean Git workflow & seed scripts for demo data (classes, streams, subjects, sample users)

**Interview Value:** Clean monorepo separation (`/frontend` Next.js JS + `/backend` FastAPI Python) with reproducible local setup.

---

## Phase 1: Core Identity, RBAC & Academic Foundation
**Goal:** Authentication and strict role/class/stream authorization across all 5 user types.
- [ ] User & Role model (`student`, `parent`, `teacher`, `hod`, `accounts`)
- [ ] Academic hierarchy: Classes, Sections, Streams (`Science`, `Commerce`, `Arts`, etc.), Subjects
- [ ] Student-Parent linking & Teacher-Subject-Class assignments
- [ ] JWT Authentication (Access + Refresh tokens or HTTP-only cookies) with `/auth/login` and `/auth/me`
- [ ] Role-based route guards in FastAPI dependencies + role-based dashboard shell/layout in Next.js
- [ ] Seed script creating ready-to-test accounts for every role

**Interview Value:** Demonstrates real RBAC + row-level/scope-level authorization (`class` + `stream` enforcement).

---

## Phase 2: Teacher Notes Upload & Scoped RAG Pipeline
**Goal:** Turn teacher-uploaded notes into a trustworthy, class-and-stream-scoped Student AI Tutor.
- [ ] File upload endpoint for Teachers (PDF / DOCX / Markdown / Text) with metadata (`class`, `stream`, `subject`, `chapter`, `uploaded_by`)
- [ ] Document ingestion pipeline (Async background task):
  - Text extraction -> Chunking (with overlap) -> Embeddings -> Vector DB storage with strict metadata tags
- [ ] Retrieval + Generation chain (LangChain):
  - Mandatory metadata filter (`class == user.class` AND `stream == user.stream`)
  - Simple, step-by-step student explanation prompt + source citations (note title, chapter/page)
  - Guardrail when a question isn't in the uploaded notes
- [ ] Frontend: Teacher Notes Manager UI + Student AI Study Chat UI (with subject filter and cited sources)

**Interview Value:** Production-style RAG with metadata-filtered multi-tenant/multi-class isolation and source grounding—not naive "dump PDF into prompt."

---

## Phase 3: Accounts Module & Parent Fee Automation
**Goal:** Real fee management for Accounts + conversational fee checking & PDF slip downloads for Parents.
- [ ] Accounts backend & UI: Fee structures, student fee ledger, payment recording, due calculation
- [ ] Dynamic **PDF Fee Slip / Receipt Generator** (e.g., ReportLab / WeasyPrint in Python)
- [ ] Parent Portal UI: Child fee summary, payment history, downloadable slips
- [ ] Chatbot integration: Parent asks *"How much fee is pending?"* or *"Download my fee receipt"* -> AI fetches exact dues / returns a secure, signed download link right in chat

**Interview Value:** Combines transactional business logic, PDF generation, and AI tool-calling for verifiable, non-hallucinated financial answers.

---

## Phase 4: Multi-Role LangGraph Agent + MCP Tool Layer
**Goal:** Upgrade the chatbot into a true **LangGraph** stateful multi-role agent backed by **MCP (Model Context Protocol)** tools.
- [ ] Build an **MCP Server** exposing domain tools safely:
  - `query_student_notes` (scoped RAG)
  - `get_child_fee_status` & `generate_fee_slip_link`
  - `submit_anonymous_complaint`
  - `schedule_ptm_meeting`
  - `get_performance_analytics`
- [ ] Build the **LangGraph Workflow**:
  - `Auth/Role Router Node` -> routes strictly to role-specific sub-agents (`StudentAgent`, `ParentAgent`, `TeacherAgent`, `HODAgent`, `AccountsAgent`)
  - Conversation memory (persisted per user/session in DB)
  - Streaming responses (SSE / WebSockets) to Next.js chat UI
- [ ] Anonymous Complaint System:
  - Student submits complaint via chatbot -> AI classifies category/urgency and routes to Teacher or HOD **without storing/exposing student identity to the recipient**
  - Teacher/HOD complaint inbox UI (view, status update: `Open` -> `In Review` -> `Resolved`)

**Interview Value:** Showcases LangGraph state machines, tool-level authorization, MCP architecture, and privacy-preserving complaint handling.

---

## Phase 5: Parent-Teacher Engagement & Automated Online PTM Rooms
**Goal:** Seamless communication and one-click/chatbot-driven virtual PTM classrooms.
- [ ] Teacher availability slots & PTM scheduling workflow
- [ ] Automated **Virtual Classroom / Online Meet Room** creation when a parent requests an online PTM via chatbot (e.g., WebRTC/LiveKit/Daily/Jitsi room link + calendar invite record)
- [ ] In-chat meeting card for Parents and Teachers to join the live room directly from the portal
- [ ] Optional AI enhancement: Post-PTM structured action-item summary saved for teacher & parent

**Interview Value:** End-to-end workflow automation triggered naturally from conversation.

---

## Phase 6: Teacher & HOD Academic Analytics + AI Insights
**Goal:** Actionable performance dashboards for Teachers and HODs.
- [ ] Marks / Exam Scores & Attendance data models + Teacher entry/CSV import UI
- [ ] **Teacher Analytics Dashboard:**
  - Identify **low performers**, **at-risk students**, and **top performers** per subject/section
  - Drill-down view of students needing extra support
- [ ] **HOD Analytics Dashboard:**
  - Cross-section comparison across all sections of a class (e.g., 10-A vs 10-B vs 10-C)
  - Top-performing students leaderboard across sections & best-performing class metrics
- [ ] Natural-language analytics queries in Teacher/HOD chatbot (e.g., *"Which students in Class 10-B dropped below 50% in Math?"*)

**Interview Value:** Real SQL/DB aggregations + visual charts + NL-to-analytics insights.

---

## Phase 7: Polish, Evaluation & Interview Readiness
**Goal:** Make the project bulletproof, observable, and impressive in demos.
- [ ] RAG & Agent Evaluation (test cases for cross-class isolation, hallucination resistance, tool-calling accuracy)
- [ ] Rate limiting, structured logging, and error handling
- [ ] Clean UI/UX polish (responsive layout, loading states, dark/light consistency, role-switch demo guide)
- [ ] Architecture diagram, README with screenshots/GIFs, and Docker Compose (`frontend`, `backend`, `db`, `vector-db`) for one-command startup

**Interview Value:** Shows production maturity—testing, security boundaries, observability, and containerized deployment.
