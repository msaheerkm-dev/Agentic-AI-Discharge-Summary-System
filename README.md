#  Agentic AI Discharge Summary System

An Agent-Based AI application that automatically extracts clinical information from hospital discharge documents, performs medication reconciliation, detects potential conflicts, applies safety checks, and generates a structured discharge summary.

This project demonstrates an Agentic AI workflow using LangGraph, LLMs, FastAPI, and Streamlit.

---

#  Features

###  Document Processing
- Upload one or more patient discharge PDFs
- Extract text from uploaded documents
- Process multiple discharge documents together

###  Agentic Workflow

The system uses multiple specialized AI agents:

#### 1. Planner Agent
- Controls workflow execution
- Decides the next agent to execute

#### 2. Extractor Agent
- Extracts structured clinical information
- Converts unstructured discharge text into JSON

#### 3. Medication Agent
- Performs medication reconciliation
- Detects:
  - Added medications
  - Removed medications
  - Continued medications

#### 4. Conflict Agent
- Detects inconsistencies and conflicts in extracted data

#### 5. Safety Agent
- Performs safety validation
- Checks:
  - Missing critical information
  - Drug interaction warnings
  - Potential clinical risks

#### 6. Summary Agent
- Generates final discharge summary
- Produces clinician-review-ready output

---

#  Architecture

```text
PDF Documents
       │
       ▼
 PDF Reader
       │
       ▼
 Planner Agent
       │
       ▼
 Extractor Agent
       │
       ▼
 Medication Agent
       │
       ▼
 Conflict Agent
       │
       ▼
 Safety Agent
       │
       ▼
 Summary Agent
       │
       ▼
 Final Discharge Summary
