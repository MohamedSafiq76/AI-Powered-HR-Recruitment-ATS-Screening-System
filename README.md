# 🤖 AI-Powered HR Recruitment & ATS Screening System

An intelligent GenAI-based recruitment platform that enables HR teams to semantically rank candidates using resume embeddings, vector search (FAISS), and hybrid ATS scoring.

Built with **Streamlit**, **SentenceTransformers**, **FAISS**, and **SQLite**, this system simulates a production-grade AI hiring assistant.

🌐 **Live Demo:** [https://ai-powered-hr-recruitment-ats-screening-system-beddhww8iwpqgg2.streamlit.app/](https://ai-powered-hr-recruitment-ats-screening-system-beddhww8iwpqgg2.streamlit.app/)

---

## 🚀 Overview

This project solves a real-world hiring challenge:
**Traditional ATS systems rely heavily on keyword matching, often missing strong candidates due to rigid filtering.**

This application introduces:
- ✅ **Semantic resume ranking**
- ✅ **Job-specific vector databases**
- ✅ **Hybrid ATS scoring** (semantic + keyword-based)
- ✅ **Role-based access** (HR & Candidate)
- ✅ **Resume parsing and intelligent search**
- ✅ **Per-job FAISS indexing** for scalable architecture

It demonstrates applied skills in **GenAI**, **embeddings**, **vector databases**, **information retrieval**, and **full-stack AI application development**.

---

## 🏗️ System Architecture

```mermaid
graph TD
    A["Streamlit (Frontend UI)"] --> B["Authentication Layer (HR Login)"]
    B --> C["Business Logic Layer"]
    C --> D["Resume Parsing (PyMuPDF)"]
    D --> E["SentenceTransformer Embeddings"]
    E --> F["FAISS Vector Database (Per Job Index)"]
    F --> G["Semantic Search + Ranking Engine"]
    G --> H["Hybrid ATS Score Calculation"]
    H --> I["SQLite Database"]
```

---

## 👤 Role-Based Features

### 🔐 HR Dashboard
- **Secure login authentication**
- **Post new job roles** with detailed descriptions
- **Automatic FAISS index creation** per job
- **View candidates** who applied
- **Add optional keyword filters**
- **Rank candidates** by semantic similarity
- **Hybrid ATS score calculation**
- **View similarity metrics**

### 👨‍💼 Candidate Dashboard
- **View available job openings**
- **Read detailed job descriptions**
- **Upload resume (PDF)**
- **Automatic resume text extraction**
- **Embedding generation**
- **Resume stored** in job-specific FAISS index
- **Receive ATS score feedback**

---

## 🧠 AI & Ranking Engine

### 1️⃣ Resume Embedding
Each resume is converted into a **384-dimensional embedding** using:
> `SentenceTransformer("all-MiniLM-L6-v2")`

These embeddings capture **semantic meaning** beyond simple keyword matches.

### 2️⃣ Job-Specific Vector Search
Each job has its own FAISS index:
- `vector_store/job_<job_id>.index`
- `vector_store/job_<job_id>.pkl`

This ensures:
- **Clean separation** of job data
- **Scalable architecture**
- **Accurate ranking** per role
- **No cross-job contamination**

### 3️⃣ Candidate Ranking
When HR initiates ranking:
> **Query** = Job Description + Additional Keywords

The system:
1. Converts query to embedding
2. Performs FAISS search (Cosine Similarity)
3. Ranks candidates accordingly

### 4️⃣ Hybrid ATS Score
Final ATS score combines:
- **70% Semantic Similarity**
- **30% Keyword Match Percentage**

> **Formula:**
> `Final ATS = (0.7 × Semantic Score × 100) + (0.3 × Keyword Match)`

This simulates real-world Applicant Tracking Systems.

---

## 🗂️ Project Structure

```bash
ai_hr_genai/
│
├── app.py                  # Main Application Entry Point
├── database.py             # SQLite Database Operations
├── embeddings.py           # FAISS & SentenceTransformer Logic
├── ats.py                  # ATS Scoring Algorithms
├── utils.py                # Helper Functions (PDF Parsing)
├── llm.py                  # LLM Feedback Generation
│
├── views/                  # UI Components
│   ├── hr_dashboard.py
│   └── candidate_dashboard.py
│
├── vector_store/           # FAISS Indices (Generated)
├── resumes/                # Uploaded Resumes (Generated)
└── hr_ai.db                # SQLite Database (Generated)
```

---

## 🛠️ Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend** | Streamlit |
| **Embeddings** | SentenceTransformers |
| **Vector DB** | FAISS |
| **Database** | SQLite |
| **Resume Parsing** | PyMuPDF |
| **Data Handling** | Pandas, NumPy |
| **Language** | Python |

---

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/MOHAMEDSAFIQ76/AI-Powered-HR-Recruitment-ATS-Screening-System.git

# Navigate to the project directory
cd ai-hr-recruitment-system

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

---

## 🎯 Key Learning Outcomes

This project demonstrates:
- **Applied Generative AI** in real-world workflow
- **Vector database architecture** design
- **Per-entity semantic indexing**
- **Information retrieval** systems
- **Hybrid scoring algorithms**
- **Full-stack AI app development**
- **Modular backend design**

---

## 📈 Future Improvements

- [x] Switch from L2 to cosine similarity (IndexFlatIP)
- [x] Add LLM-based resume feedback
- [ ] Skill extraction using NLP
- [ ] Experience detection (e.g., "3+ years")
- [ ] Recruiter notes system
- [x] Multi-user authentication from database
- [x] Cloud deployment with persistent storage
- [ ] REST API layer (FastAPI)
