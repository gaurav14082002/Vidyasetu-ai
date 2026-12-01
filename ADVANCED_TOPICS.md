# VidyaSetu AI — Advanced AI & Agentic RAG Topics

This document tracks the **advanced AI engineering features** beyond the core ERP and basic RAG setup. Implementing these transforms **VidyaSetu AI** from a standard RAG + dashboard project into an **8.5–9/10 production-grade AI Engineer showcase**.

---

## Part 1: Advanced RAG Upgrades (Beyond Basic Vector Search)

### 1. Corrective / Agentic RAG (CRAG) with LangGraph
Instead of blindly sending the top-k vector chunks straight to the LLM, build a self-correcting retrieval workflow in **LangGraph**:
1. **Retrieve:** Fetch candidate chunks from teacher notes filtered strictly by the student's `class` and `stream`.
2. **Retrieval Grader Node:** Evaluate whether the retrieved chunks actually contain relevant information to answer the student's question.
3. **Query Rewriter Node (Fallback Loop):** If relevance is low (e.g., messy phrasing, typos, or Hinglish), rewrite the query into clean academic terms and re-run retrieval.
4. **Safe Refusal + Teacher Doubt Loop:** If the teacher's notes still do not cover the topic, refuse honestly (*"This topic isn't covered in your teacher's uploaded notes yet"*) and offer a **1-click "Forward Doubt to Teacher"** action—eliminating hallucinations.

### 2. Hybrid Search + Cross-Encoder Reranking
- **Why Vector-Only Search Falls Short:** Pure semantic search struggles with exact textbook terms such as `"Ohm's Law"`, `"Article 21"`, dates, or `"Exercise 4.2 Q5"`.
- **Implementation:**
  - Run **Dense Vector Search** (semantic meaning) + **BM25 / Full-Text Keyword Search** (exact terms/formulas).
  - Merge the top candidates (e.g., top 20) and pass them through a **Reranker** (e.g., FlashRank or a Cross-Encoder) to select the sharpest top 4 chunks.

### 3. Multimodal Notes Ingestion (Diagrams, Tables & Notebook Photos)
- School notes heavily rely on **diagrams, flowcharts, math equations, and scanned/handwritten pages**.
- During teacher note ingestion, parse tables cleanly and generate Vision-LLM descriptions/captions for embedded diagrams so visual material becomes searchable in RAG.
- Allow students to upload a **photo of a textbook or notebook problem** and receive step-by-step hints grounded in their teacher's notes.

### 4. Side-by-Side Interactive Citation Viewer
- Every RAG answer includes structured citations (e.g., `[Physics Ch. 3 — Motion, Page 4]`).
- Clicking a citation badge in the Next.js chat UI opens the exact matched note excerpt or PDF page side-by-side so students can verify the source directly.

---

## Part 2: Autonomous AI Agents (Agents That Take Action)

### 5. Adaptive Quiz & Weak-Topic Detector Agent *(Student → Teacher Loop)*
- After a student studies a chapter in chat, the agent generates a **5-question adaptive mini-quiz strictly grounded in the teacher's notes**.
- It grades responses, logs weak sub-topics to the student's learning profile, and surfaces aggregated insights to the teacher:
  > *"64% of Class 10-A struggled with Quadratic Discriminants in quizzes and doubts this week — recommended for tomorrow's revision."*

### 6. Pre-PTM Briefing & Post-PTM Action Agent *(Parent + Teacher)*
- **Before an Online PTM:** Automatically compiles attendance trends, subject score changes, pending fees, and frequent student doubt areas into a **1-page Student Briefing Card** for the teacher and parent.
- **After the PTM:** Converts quick teacher bullet points/notes into a **structured 2-week study & action plan** shared with the parent.

### 7. Early-Warning & Intervention Agent *(Background Agent + Human-in-the-Loop)*
- Periodically analyzes exam score drops, attendance dips, and declining portal engagement to flag **at-risk students** early.
- Drafts a personalized parent-outreach message that requires **1-click Teacher/HOD approval** before sending (demonstrating the LangGraph *Human-in-the-Loop* pattern).

---

## Part 3: Production AI Engineering & Interview Differentiators

### 8. Hinglish & Multilingual Query Support
- Students and parents frequently write in mixed Hindi-English (e.g., *"Sir Newton ka 3rd law easy me samjhao"*).
- Normalize Hinglish student queries during retrieval while keeping explanations simple, and allow parents to interact in their preferred language.

### 9. Automated RAG & Security Evaluation Suite (`evals/`)
- Build an automated evaluation pipeline measuring:
  - **Retrieval Precision / Hit Rate:** Does Hybrid + Rerank surface the right note chunk?
  - **Faithfulness / Groundedness:** Does the model refuse when answers are missing from notes?
  - **Cross-Class & Prompt-Injection Isolation:** Verify that a Class 10 student cannot retrieve Class 12 notes or another student's data even under adversarial prompts.

### 10. Streaming, Latency & Trace Observability
- Stream LangGraph agent outputs via **Server-Sent Events (SSE)** to Next.js for low Time-to-First-Token (TTFT).
- Log per-request traces (LangGraph nodes visited, MCP tools invoked, token usage, cost, and latency) for debugging and interview demos.
