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












///////////////////////////////
Ran list workspace files
Analyzed ROADMAP.md:L1-100
Ran check backend directory and Python version
Ran check installed Python packages
Analyzed .gitignore:L1-30
Created requirements.txt
Created main.py
Ran create Python virtual environment
Ran install FastAPI and Uvicorn dependencies · Exited with code 1
Ran install FastAPI and Uvicorn dependencies
Ran verify FastAPI routes via ASGI
Analyzed main.py:L1-51

I created a working starter FastAPI app inside your project's `backend` folder and verified all of its routes:

- [requirements.txt](file:///Users/gaurav/Desktop/school%20erp/backend/requirements.txt) — lists `fastapi` and `uvicorn` (like `dependencies` in `package.json`).
- [main.py](file:///Users/gaurav/Desktop/school%20erp/backend/main.py) — a 51-line student API tailored to your School ERP project.
- `backend/.venv/` — an isolated Python virtual environment (like a local `node_modules` folder, already ignored by [.gitignore](file:///Users/gaurav/Desktop/school%20erp/.gitignore#L24)).

---

### 1. Express.js → FastAPI Cheat Sheet

| Express.js (Node) | FastAPI (Python) | What it does |
|---|---|---|
| `package.json` | [requirements.txt](file:///Users/gaurav/Desktop/school%20erp/backend/requirements.txt) | Lists project packages |
| `node_modules/` | `.venv/` | Isolated folder for installed packages |
| `import express from "express"` | `from fastapi import FastAPI` | Imports the web framework |
| `const app = express()` | `app = FastAPI()` | Creates your server app instance |
| `app.use(express.json())` | Built-in automatically | Parses incoming JSON bodies |
| `Zod` / `Joi` validation | `class ... (BaseModel):` | Validates JSON body & auto-returns `422` errors |
| `app.get("/path", (req, res) => ...)` | `@app.get("/path")` + `def fn():` | Registers a `GET` route handler |
| `req.params.id` | `def fn(student_id: int):` | Reads & converts URL path params |
| `req.query.class_name` | `def fn(class_name: str \| None = None):` | Reads optional query params |
| `res.status(404).json(...)` | `raise HTTPException(status_code=404, ...)` | Sends an HTTP error response |
| `res.json(data)` | `return data` | Serializes dicts/lists to JSON automatically |
| `nodemon server.js` | `uvicorn main:app --reload` | Runs the dev server with auto-reload |

> **Biggest FastAPI perk:** Unlike Express, FastAPI automatically generates interactive API docs at `/docs` (Swagger UI) directly from your Python type hints.

---

### 2. Line-by-Line Explanation of [main.py](file:///Users/gaurav/Desktop/school%20erp/backend/main.py)

#### Imports & App Setup (`L1`–`L4`)
```python
1: from fastapi import FastAPI, HTTPException
2: from pydantic import BaseModel
3:
4: app = FastAPI(title="VidyaSetu Starter API", version="0.1.0")
```
- **Line 1:** `from fastapi import FastAPI, HTTPException` — Just like `import express from "express"`, this pulls in `FastAPI` (the framework class) and `HTTPException` (used to return error status codes like `404`).
- **Line 2:** `from pydantic import BaseModel` — Pydantic comes installed with FastAPI. `BaseModel` lets you define the expected JSON shape of a request body (similar to defining a Zod schema in Node).
- **Line 4:** `app = FastAPI(...)` — Creates your API application object, equivalent to `const app = express()`. Notice Python doesn't use `const`/`let` or semicolons `;`. Passing `title` and `version` labels the auto-generated `/docs` page.

---

#### Request Body Schema (`L7`–`L10`)
```python
7: class StudentCreate(BaseModel):
8:     name: str
9:     class_name: str
10:    stream: str | None = None
```
- **Line 7:** Defines a class named `StudentCreate` that inherits from `BaseModel` (like `class StudentCreate extends BaseModel` in JS). **Important Python rule:** Python uses **4-space indentation** instead of `{ ... }` curly braces to group code blocks inside classes, functions, `if` statements, and loops.
- **Line 8–9:** `name: str` and `class_name: str` mean both fields are **required** strings in incoming JSON. Notice the `: str` syntax—those are Python **type hints** (similar to TypeScript!).
- **Line 10:** `stream: str | None = None` — `None` is Python's `null`. The `|` means "or", so `stream` can be a string or `None`, and `= None` makes it **optional** (defaults to `None` if omitted).

---

#### Fake In-Memory Database (`L13`–`L16`)
```python
13: students_db = [
14:     {"id": 1, "name": "Aarav Sharma", "class_name": "11", "stream": "Science"},
15:     {"id": 2, "name": "Diya Patel", "class_name": "10", "stream": None},
16: ]
```
- **Lines 13–16:** A Python `list` (just like a JS Array `[...]`) holding two `dict` objects (dictionaries, just like JS objects `{...}`—except keys must be quoted strings like `"id"`). Notice `None` instead of `null`.

---

#### Route 1: Health Check (`L19`–`L21`)
```python
19: @app.get("/")
20: def health_check():
21:     return {"status": "ok", "message": "FastAPI server is running!"}
```
- **Line 19:** `@app.get("/")` — The `@` symbol is a Python **decorator**. It wraps the function right below it and attaches it to `GET /`. In Express, this is `app.get("/", (req, res) => { ... })`.
- **Line 20:** `def health_check():` — `def` stands for "define function" (like `function health_check()` in JS).
- **Line 21:** `return {...}` — Instead of calling `res.json({...})`, you simply `return` a Python dictionary and FastAPI converts it to JSON with status `200 OK`.

---

#### Route 2: List Students + Query Parameter (`L24`–`L30`)
```python
24: @app.get("/students")
25: def get_students(class_name: str | None = None):
26:     if class_name is None:
27:         return {"students": students_db}
28:
29:     filtered = [s for s in students_db if s["class_name"] == class_name]
30:     return {"students": filtered}
```
- **Line 24:** Registers `GET /students`.
- **Line 25:** Because `class_name` is **not** in the URL path `"/students"`, FastAPI automatically treats it as a **query parameter** (like `GET /students?class_name=11`, equivalent to `req.query.class_name`). Because it has `= None`, the query param is optional.
- **Line 26–27:** `if class_name is None:` — No parentheses needed around conditions in Python. If no filter was passed, return all students.
- **Line 29:** `[s for s in students_db if s["class_name"] == class_name]` — This is a **list comprehension**. It's Python's shortcut for JS `.filter()`:
  - Express/JS equivalent: `const filtered = students_db.filter(s => s.class_name === class_name)`
  - Notice `s["class_name"]` uses bracket access because `s` is a dictionary (Python dicts don't use dot notation `s.class_name`).
- **Line 30:** Returns the filtered list wrapped in a JSON object.

---

#### Route 3: Get One Student + Path Parameter + 404 (`L33`–`L39`)
```python
33: @app.get("/students/{student_id}")
34: def get_student(student_id: int):
35:     for student in students_db:
36:         if student["id"] == student_id:
37:             return student
38:
39:     raise HTTPException(status_code=404, detail="Student not found")
```
- **Line 33:** `{student_id}` is a **path parameter** (Express uses `:studentId`, FastAPI uses `{student_id}`).
- **Line 34:** Because the function parameter name `student_id` matches `{student_id}`, FastAPI extracts it from the URL (like `req.params.studentId`) **and** converts it to an integer (`int`) automatically! If someone visits `/students/abc`, FastAPI rejects it with a `422` validation error before your function even runs.
- **Lines 35–37:** Loops through `students_db` (like `for (const student of students_db)` in JS). If the `id` matches, returns that student dictionary immediately.
- **Line 39:** `raise HTTPException(...)` — `raise` is Python's `throw`. If the loop finishes without finding a match, throwing `HTTPException` tells FastAPI to respond with HTTP `404` and JSON `{"detail": "Student not found"}` (just like `return res.status(404).json({ detail: "Student not found" })`).

---

#### Route 4: Create Student + Request Body (`L42`–`L51`)
```python
42: @app.post("/students", status_code=201)
43: def create_student(payload: StudentCreate):
44:     new_student = {
45:         "id": len(students_db) + 1,
46:         "name": payload.name,
47:         "class_name": payload.class_name,
48:         "stream": payload.stream,
49:     }
50:     students_db.append(new_student)
51:     return new_student
```
- **Line 42:** Registers `POST /students` and sets the default success status code to `201 Created` (instead of `200`).
- **Line 43:** `payload: StudentCreate` — Because `StudentCreate` is a Pydantic `BaseModel`, FastAPI reads the JSON body (`req.body`), validates every field and type against `StudentCreate`, and passes the validated object as `payload`. If `name` or `class_name` is missing, FastAPI automatically returns a clear `422` error telling the client what field failed.
- **Line 45:** `len(students_db)` is Python's version of `students_db.length`.
- **Lines 46–48:** Because `payload` is a Pydantic model object (not a dict), you read its properties with dot notation (`payload.name`).
- **Line 50:** `students_db.append(new_student)` — `.append()` is Python's `.push()` for lists.
- **Line 51:** Returns the newly created student as JSON with status `201`.

---

### 3. How to Run and Play With It

Open a terminal and run:

```bash
cd "/Users/gaurav/Desktop/school erp/backend"
source .venv/bin/activate
uvicorn main:app --reload
```

- `main` = the file `main.py`  
- `app` = the `app = FastAPI(...)` variable inside `main.py`
- `--reload` = auto-restarts on file save (just like `nodemon`)

Once running, open these in your browser:
1. **`http://127.0.0.1:8000/docs`** — Interactive Swagger UI where you can click **Try it out** to test `GET /students`, `GET /students/{student_id}`, and `POST /students` without writing any frontend or curl commands.
2. **`http://127.0.0.1:8000/students?class_name=11`** — Test query filtering directly in the browser.

If you'd like, next we can walk through how `async def` works in Python vs `async/await` in Node.js, or organize `backend/` into separate route/schema files (`APIRouter`, just like `express.Router()`) as listed in Phase 0 of [ROADMAP.md](file:///Users/gaurav/Desktop/school%20erp/ROADMAP.md#L12).