# 🤖 AI Code Review Agent

An AI-powered code review agent that analyzes public GitHub Python repositories using **AST parsing** and **Groq LLM-based code intelligence**, generating actionable review comments with severity ratings and confidence scoring.

---

## 📌 Project Overview

AI Code Review Agent is an intelligent developer tool that automates code analysis for Python repositories.

The application allows users to:

- Enter a public GitHub repository URL
- Automatically clone the repository
- Discover and filter Python source files
- Parse code structure using Abstract Syntax Tree (AST)
- Chunk large files for efficient LLM processing
- Perform AI-powered code reviews using Groq LLM
- Generate severity-based findings
- Assign confidence scores to findings
- Flag uncertain findings for manual verification
- Download a complete markdown review report

This project demonstrates practical implementation of **Agentic AI workflows**, **LLM orchestration**, and **software engineering automation**.

---

## ✨ Features

- 🔗 Public GitHub repository ingestion
- 📂 Automatic repository cloning using GitPython
- 🧠 Python AST parsing for structural code analysis
- 🤖 AI-powered code review using Groq LLM
- ⚠ Severity classification (Low / Medium / High)
- 📊 Confidence scoring system
- 🚨 "VERIFY THIS" labeling for uncertain findings
- 📈 Streamlit metrics dashboard
- 📥 Downloadable markdown review reports
- 🖥 Interactive Streamlit web interface

---

## 🏗 System Architecture

```text
User Inputs GitHub Repository URL
              ↓
Repository Validation
              ↓
Clone Repository (GitPython)
              ↓
Python File Discovery
              ↓
Source File Filtering
              ↓
AST Parsing
              ↓
Code Chunking
              ↓
Groq LLM Review Engine
              ↓
Structured JSON Parsing
              ↓
Confidence Classification
              ↓
Streamlit Dashboard Visualization
              ↓
Markdown Report Export



🛠 Tech Stack
Backend
Python 3.x
AI / LLM
Groq API
Llama 3.3 70B Versatile
Frameworks / Libraries
Streamlit
GitPython
python-dotenv
AST (built-in Python module)
JSON
os / shutil / stat

📂 Project Structure
ai-code-review-agent/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
│
├── core/
│   ├── clone_repo.py
│   ├── parser.py
│   ├── reviewer.py
│   ├── confidence.py
│   └── report.py
│
├── temp_repos/
└── reports/


⚙ Installation & Setup

1. Clone the repository
git clone <your-github-repo-url>
cd ai-code-review-agent

2. Create virtual environment Windows
python -m venv venv
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Configure environment variables

Create a .env file:

GROQ_API_KEY=your_groq_api_key_here

5. Run the application
streamlit run app.py
📷 Application Workflow
Launch Streamlit application
Enter a public GitHub repository URL
Click Analyze Repository
Repository gets cloned locally
Python files are filtered and processed
Code is chunked for LLM analysis
AI generates structured review findings
Dashboard displays:
Total issues
High severity findings
Verification-required findings
Download markdown review report
Example Test Repositories
https://github.com/psf/requests
https://github.com/pallets/click
https://github.com/fastapi/fastapi
https://github.com/PyCQA/bandit



📌 Confidence Scoring Logic
Confidence Score	  Label
80 - 100    HIGH      CONFIDENCE
60 - 79	   MODERATE   CONFIDENCE
Below 60	          VERIFY THIS


⚠ Current Limitations
Supports only Python repositories
Public repositories only
Limited file analysis for API efficiency
Large repositories may be partially analyzed
LLM outputs may occasionally contain false positives
Multi-file contextual reasoning is limited

🚀 Future Improvements
JavaScript / Go repository support
GitHub Pull Request inline commenting
Multi-agent orchestration
Better vulnerability detection
Cross-file dependency analysis
Code quality scoring
Authentication for private repositories
Docker deployment support

🎯 Learning Outcomes Demonstrated

This project demonstrates:

Agentic AI pipeline design
LLM prompt engineering
AST-based code analysis
API integration
Error handling
Streamlit application development
AI confidence scoring
Responsible AI uncertainty labeling

👨‍💻 Author

Harshit Pathak

B.Tech — Artificial Intelligence & Data Science
Freelance Developer | AI Enthusiast

📄 License

This project is built for educational and internship evaluation purposes.


## Dashboard Preview

![Dashboard Preview](assets/dashboard.png)



## Live Demo
https://ai-code-review-agent-apkdtkuwsfrksyhy6jqjuv.streamlit.app/