# VidyaSetu AI — Project Context & Master Blueprint

> [!CAUTION]
> **PERMANENT FILE — DO NOT DELETE.**
> This file is the living source of truth for **VidyaSetu AI** (the School ERP + AI platform). Read this file before starting new features or architectural changes so all decisions stay aligned with the project's motive, user roles, and developer skillset.

---

## 1. Project Motive & Vision

We are building an **AI-first, role-aware School ERP platform** designed as a **real-world, interview-grade flagship solution** (not a toy CRUD app).

Modern schools need more than static forms and spreadsheets. Our platform brings **automation and intelligent assistance** to every stakeholder in a school ecosystem—**Students, Parents, Teachers/Staff, HODs (Heads of Department), and the Accounts Team**—unified around a **context-aware, multi-role AI Chatbot** that adapts its reasoning, tools, and data access strictly based on who is logged in.

### Core Philosophy
1. **Role-Aware Intelligence:** One unified portal and AI assistant that behaves differently for a Student, Parent, Teacher, HOD, or Accounts Officer.
2. **Strict Authorization & Data Isolation:** Every user only sees and queries data they are authorized for (e.g., a Class 11 Science student can only ask RAG questions grounded in Class 11 Science notes).
3. **Real Automation over Static UI:** The AI doesn't just chat—it retrieves teacher-verified notes (RAG), generates downloadable fee slips, schedules/creates online Parent-Teacher Meeting (PTM) rooms, routes anonymous complaints, and surfaces academic analytics.

---

## 2. Developer Profile & Technical Preferences

### Existing Skills & Knowledge
- **Frontend:** React.js, Next.js, JavaScript
- **Backend (Existing Strength):** Node.js, Express.js
- **Backend (Target Growth Stack for this Project):** Python, FastAPI
- **Databases:** MongoDB (strong), SQL (foundational/intermediate knowledge)
- **AI & Agentic Stack:** LangChain, LangGraph, MCP (Model Context Protocol), RAG (Retrieval-Augmented Generation), Embeddings, Vector Databases

### Explicit Stack Decisions
- **Frontend:** Next.js (App Router) in **pure JavaScript** (`.js` / `.jsx`, no TypeScript) + Tailwind CSS inside `/frontend`.
- **Backend:** **Python + FastAPI** inside `/backend` — chosen deliberately to deepen Python/FastAPI skills alongside LangChain and LangGraph rather than splitting Node/Express and Python unnecessarily.
- **Language Preference in Conversation:** All assistant explanations and discussions must always be in **English**.

---

## 3. Stakeholder Roles & Functional Requirements

### 3.1 Student
- **Authenticated Access (Class & Stream Scoped):**
  - Logs in using Student ID.
  - Profile carries `class` (e.g., Class 11, Class 12) and `stream` (e.g., Science, Commerce, Arts) + `section`.
  - Strict authorization ensures the student can **only** access subjects and notes belonging to their own class and stream.
- **RAG-Powered AI Study Assistant:**
  - Uses LLM intelligence grounded in **teacher-uploaded notes** (via embeddings + vector database).
  - Explains concepts in simple, student-friendly language with references back to the teacher's notes—helping students learn deeply without needing external tuition.
- **Doubts & Anonymous Complaints via Chatbot:**
  - Students can raise unresolved doubts or submit **anonymous complaints** directly through the chatbot.
  - Complaints can be routed to the relevant **Teacher** or escalated to the **HOD**, while protecting the student's anonymity (decoupling complaint storage from visible sender identity).

### 3.2 Parent
- **Dedicated Parent Login:**
  - Separate Parent ID linked to their child/children's records.
- **Teacher Engagement & Online PTM Automation:**
  - Parents can connect/schedule calls with teachers directly through the portal/chatbot.
  - When a parent cannot physically attend a Parent-Teacher Meeting (PTM), the chatbot can **automatically create/schedule an online meeting room (virtual classroom)** for the teacher and parent to discuss student progress.
- **Fee Inquiries & Direct Slip Downloads via Chatbot:**
  - Parents can ask natural-language questions like *"How much fee is due for my child?"* or *"Give me last month's fee receipt."*
  - The chatbot queries live account records and provides a **direct download link/trigger for the fee slip/receipt** right inside the chat and portal.

### 3.3 Teacher / Staff
- **Notes Upload & Knowledge Ingestion:**
  - Upload subject notes (PDF/docs/text) tagged by `class`, `stream`, `subject`, and `chapter`.
  - Uploaded notes are saved in the database, chunked, embedded, and indexed into the vector database so students can immediately query them via RAG.
- **Student Performance Analytics:**
  - Track student marks, attendance, and engagement.
  - Identify **low performers vs. high performers** and highlight students who need extra attention or remedial support.
- **Parent Communication & Doubt/Complaint Handling:**
  - Participate in scheduled calls / online PTM rooms and respond to student doubts.

### 3.4 HOD (Head of Department)
- **Department & Cross-Section Analytics:**
  - View performance across **all sections of a class** (e.g., 10-A, 10-B, 10-C).
  - Identify **top-performing students** across sections and compare **which class/section is performing best** or falling behind.
- **Escalation & Anonymous Complaint Review:**
  - Receive and track escalated/anonymous student complaints routed from the chatbot without exposing student identity.

### 3.5 Accounts Team
- **Fee & Payment Management:**
  - Manage student fee structures, pending dues, payment history, and generate official fee slips/receipts.
  - Provides the authoritative financial data that Parents query and download through the portal and chatbot.

---

## 4. AI Architecture & Interview-Grade Design Principles

1. **Multi-Role LangGraph Agent Architecture:**
   - A central **Supervisor / Role-Router Node** inspects the verified JWT/session role (`student`, `parent`, `teacher`, `hod`, `accounts`) before any graph execution.
   - Each role gets its own **dedicated subgraph + allowed tools** (e.g., Students cannot invoke fee-lookup or analytics tools; Parents cannot invoke teacher-note-ingestion tools).
2. **Scoped RAG (Metadata-Filtered Retrieval):**
   - Vector chunks store metadata (`class_id`, `stream`, `subject`, `teacher_id`, `chapter`).
   - Retrieval enforces mandatory metadata filters from the authenticated student's token—preventing cross-class data leakage or prompt-injection bypasses.
   - Responses include **citations** (document name, chapter/page) and gracefully handle "not covered in class notes" cases.
3. **MCP (Model Context Protocol) Tool Layer:**
   - Expose ERP capabilities (Fee Lookup & Slip Generator, PTM Room Scheduler, Complaint Router, Student Analytics Query) as clean **MCP servers/tools** consumed by the LangGraph agent—showcasing modern, standardized AI-to-system integration.
4. **Privacy-Preserving Anonymous Complaints:**
   - Store anonymous complaints without linking `student_id` to the visible Teacher/HOD record (or use a one-way cryptographic/admin-only audit token if abuse prevention is needed), demonstrating real-world security thinking.
5. **Hybrid Data Strategy:**
   - Operational data & financial/academic records (Users, Classes, Marks, Fees, Meetings) + Vector embeddings for RAG—structured cleanly so queries, aggregations, and semantic search are fast and reliable.

---

## 5. Project Identity

- **Official Name:** **VidyaSetu AI**
- **Tagline:** *Intelligent Multi-Role School ERP & Agentic AI Platform*
- **Why this name:** *Vidya* (knowledge) + *Setu* (bridge) + *AI*—symbolizes an intelligent bridge connecting Students, Parents, Teachers, HODs, and Accounts on one automated platform.
