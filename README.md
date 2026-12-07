
<div align="center">

# 📊 ResumeIQ

https://resumeiq-by-sumit.streamlit.app/

### Intelligent Resume Screening & Skill Gap Analyzer

**Analyze. Improve. Get Job Ready.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

![Version](https://img.shields.io/badge/Version-1.0-8B5CF6)
![Status](https://img.shields.io/badge/Status-Active-success)

A career intelligence dashboard designed to help job seekers identify skill gaps and prepare for their target job roles.

</div>

---

## 📌 Project Overview

ResumeIQ is a Python-based resume screening and skill gap analysis application that compares a candidate's resume with a target job description.

The application extracts resume content, identifies technical skills using Regular Expressions, calculates skill coverage, and provides personalized learning recommendations through an interactive dashboard.

## 🎯 Project Objectives

- Simplify resume analysis.
- Identify job-specific skill gaps.
- Visualize matched and missing skills.
- Provide actionable learning recommendations.
- Help candidates improve their job readiness.
- Generate downloadable analysis reports.

## ✨ Key Features

| Feature | Description |
|---|---|
| Resume Upload | Supports PDF, DOCX and TXT |
| Text Extraction | Automatically extracts resume content |
| Smart Skill Detection | Regex-based matching with skill aliases |
| Skill Database | Supports 38 skills |
| Skill Gap Analysis | Matched, missing and additional skills |
| Match Score | Job-specific skill coverage percentage |
| Data Visualization | Interactive bar and donut charts |
| Learning Roadmap | Skill-based learning recommendations |
| Resume Review | Automated structure checklist |
| Report Export | Download TXT and CSV reports |
| Sample Demo | Explore using fictional resume data |
| Modern UI | Professional dark-themed dashboard |

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application and dashboard |
| Pandas | Data processing and analysis |
| Regular Expressions | Skill identification |
| PyMuPDF | PDF text extraction |
| Python-docx | Word document processing |
| HTML & CSS | User interface customization |
| Vega-Lite | Interactive visualization |
| Git & GitHub | Version control |

## ⚙️ System Workflow

```mermaid
flowchart TD
    A[Upload Resume] --> B[Extract Resume Text]
    B --> C[Detect Resume Skills]
    D[Enter Job Description] --> E[Detect Job Skills]
    C --> F[Skill Gap Analysis]
    E --> F
    F --> G[Calculate Match Score]
    G --> H[Analytics Dashboard]
    H --> I[Learning Recommendations]
    H --> J[Resume Review]
    H --> K[Download Report]
```

## 📐 Skill Matching Logic

The application uses Python set operations:

- Matched Skills: Resume Skills intersection Job Skills
- Missing Skills: Job Skills minus Resume Skills
- Additional Skills: Resume Skills minus Job Skills

### Match Score Formula

Skill Match (%) = (Matched Skills / Detected Job Skills) × 100

### Example Analysis

| Metric | Result |
|---|---|
| Required Skills | 5 |
| Matched Skills | 3 |
| Missing Skills | 2 |
| Skill Match | 60% |

## 📂 Project Structure

```text
ResumeIQ-Skill-Gap-Analyzer/
│
├── app.py
├── requirements.txt
├── venv
├── README.md
├── .gitignore
│
└── .streamlit/
    └── config.toml
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/thesumitbhalerao/ResumeIQ-Skill-Gap-Analyzer.git
```

### 2. Navigate to the project folder

```bash
cd ResumeIQ-Skill-Gap-Analyzer
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

## 📖 How to Use

1. Open the application.
2. Select sample demo or upload your resume.
3. Enter your target job role.
4. Paste the job description.
5. Review the skill match score.
6. Explore matched and missing skills.
7. Follow the learning recommendations.
8. Download the analysis report.

## 🧪 Testing

Run the core function tests:

```bash
python -m unittest test_engine.py
```

## 🔮 Future Enhancements

- MySQL database integration.
- Consent-based analysis history.
- NLP-based semantic skill matching.
- TF-IDF and cosine similarity.
- OCR support for scanned resumes.
- Required and preferred skill classification.
- Advanced career analytics.

## 🔒 Privacy and Limitations

ResumeIQ uses keyword-based skill analysis. It does not verify actual skill proficiency, predict hiring outcomes, or represent an employer's ATS score.

Uploaded resumes are processed by the Streamlit application server. No application database or external AI API is currently used.

For the public demo, use fictional or anonymized resume information.

## 👨‍💻 Developer

**Sumit Vinod Bhalerao**

Pursuing Master in Computer Application

Aspiring Data Analyst | Python | SQL | Data Analytics

[![GitHub](https://img.shields.io/badge/GitHub-thesumitbhalerao-181717?style=for-the-badge&logo=github)](https://github.com/thesumitbhalerao)

---

<div align="center">

### ⭐ If you find this project useful, consider giving it a star!

**Built with Python, Logic and Curiosity.**

Made with ❤️ by Sumit Bhalerao

</div>
