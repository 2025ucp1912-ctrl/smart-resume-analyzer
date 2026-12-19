# Smart Resume Analyzer with AI-Based Feedback

> An AI capstone project built for **SkillOrbit** that analyzes resumes against a chosen target role and delivers a score, skill-gap report, and actionable feedback.

🔗 **Live Demo:** [https://divit1912.pythonanywhere.com](https://divit1912.pythonanywhere.com)

---

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Folder Structure](#folder-structure)
- [Database Schema](#database-schema)
- [Local Installation](#local-installation)
- [Deployment](#deployment)
- [Future Enhancements](#future-enhancements)
- [Author](#author)

---

## Project Overview

Job seekers often don't know why their resume gets rejected. **Smart Resume Analyzer** lets a user upload a resume (PDF or DOCX), select a target job role, and instantly receive:

- An overall **match score** for the chosen role
- A list of **detected skills** and **missing skills**
- Clear, rule-based **feedback** to improve the resume

The system uses classical NLP techniques (tokenization, keyword matching, and regular expressions) rather than external LLM APIs, so it is fast, free to run, and fully self-contained.

---

## Features

### Module 1 — Resume Upload & Role Selection
- Upload resumes in **PDF** or **DOCX** format
- Select a **target role** from a dropdown
- File type and size validation with friendly error messages

### Module 2 — Text Extraction & Parsing
- Extract raw text from PDF (PyPDF2) and DOCX (python-docx) files
- Clean and normalize text (whitespace, casing, special characters)
- Detect contact details and key sections (Education, Experience, Skills, Projects) using regex

### Module 3 — Skill Detection & Gap Analysis
- Tokenize and match resume content against a role-specific skill dictionary
- Identify **matched skills** and **missing skills** for the selected role

### Module 4 — Scoring Engine
- Compute an overall resume score based on skill coverage, section completeness, and keyword relevance
- Store results in SQLite for later retrieval

### Module 5 — AI-Based Feedback & Results Dashboard
- Generate personalized, actionable suggestions based on the score and gaps
- Display results in a clean, responsive Tailwind-styled dashboard
- View history of previously analyzed resumes

> **Note:** Adjust the module descriptions above to match your official capstone module names.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.9+ |
| Backend Framework | Flask |
| Database | SQLite |
| Frontend Styling | Tailwind CSS (CDN) |
| PDF Parsing | PyPDF2 |
| DOCX Parsing | python-docx |
| NLP / Text Processing | NLTK, Regular Expressions (`re`) |

---

## Folder Structure

```
Smart-Resume-Analyzer/
├── app.py                  # Flask app factory + routes (/, /analyze, /results/<id>)
├── database.py             # get_db(), init_db() (runs schema.sql), query helpers
├── schema.sql              # SQLite schema
├── requirements.txt        # flask, pdfplumber (or PyPDF2), python-docx, spacy, nltk
│
├── services/               # one file per capstone module
│   ├── parser.py           # Module 1: PDF/DOCX → text
│   ├── scorer.py           # Module 2: rule-based resume score (out of 100)
│   ├── ats_checker.py      # Module 3: keyword matching vs. role keywords (spaCy/NLTK)
│   └── feedback.py         # Module 4: turns scores + missing skills into suggestions
│
├── data/
│   └── role_keywords.json  # {"Data Analyst": ["sql", "excel",  "power             bi", ...], ...}
│
├── templates/
│   ├── index.html          # upload + role dropdown
│   └── dashboard.html      # Module 5: scores, missing skills, suggestions
│
│
├── uploads/                # saved resumes (add to .gitignore)
├── instance/
│   └── resume_analyzer.db  # created by init_db() (add to .gitignore)
│
├── .gitignore
└── README.md
```

---

## Database Schema

| Table | Purpose | Key Columns |
|---|---|---|
| `resumes` | Stores uploaded resume metadata | `id`, `filename`, `target_role`, `extracted_text`, `uploaded_at` |
| `scores` | Stores analysis scores | `id`, `resume_id`, `overall_score`, `created_at` |
| `missing_skills` | Stores skill gaps per resume | `id`, `resume_id`, `skill_name` |

---

## Local Installation

### Prerequisites
- Python 3.9 or higher
- `pip` and `git`

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/2025ucp1912-ctrl/smart-resume-analyzer.git
   cd smart-resume-analyzer
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download required NLTK data**
   ```bash
   python -m nltk.downloader punkt stopwords
   ```

5. **Initialize the database**
   ```bash
   python -c "from database.db import init_db; init_db()"
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

7. **Open in your browser**
   ```
   https://divit1912.pythonanywhere.com/
   ```

### Sample `requirements.txt`
```
Flask
PyPDF2
python-docx
nltk
```

---

## Deployment

The app is deployed on **PythonAnywhere**:

👉 **[https://divit1912.pythonanywhere.com](https://divit1912.pythonanywhere.com)**

Quick deployment outline:
1. Upload the project (or clone from GitHub) in a PythonAnywhere Bash console
2. Create a virtualenv and run `pip install -r requirements.txt`
3. Configure a new **Flask web app** and point the WSGI file to `app.py`
4. Download NLTK data in the console and initialize the database
5. Reload the web app

---

## Future Enhancements

- Support for more roles and a larger skill taxonomy
- Resume–job description comparison
- Downloadable PDF analysis report
- User accounts and saved analysis history

---

## Author

**Divit Hirenkumar Mewada**
SkillOrbit AI Capstone Project
[GitHub](https://github.com/2025ucp1912-ctrl) 