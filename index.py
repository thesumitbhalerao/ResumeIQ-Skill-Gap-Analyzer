
import streamlit as st
import pymupdf
import pandas as pd
import re

from docx import Document
from io import BytesIO
from datetime import datetime

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ResumeIQ | Skill Gap Analyzer",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. PROFESSIONAL CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg, #0b1020, #171b35, #21183d
    );
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

div[data-testid="stMetric"] {
    background: rgba(139, 92, 246, 0.08);
    border: 1px solid rgba(139, 92, 246, 0.25);
    border-radius: 16px;
    padding: 20px;
}

div[data-testid="stMetricValue"] {
    color: #A78BFA;
    font-weight: 700;
}

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(
        90deg, #7657ff, #a855f7
    );
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.6rem 1.2rem;
    transition: transform 0.2s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    transform: translateY(-2px);
    color: white;
}

div[data-testid="stAlert"] {
    border-radius: 12px;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

h1, h2, h3 {
    animation: fadeIn 0.6s ease-out;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. SKILL DATABASE WITH ALIASES
# ==========================================

SKILL_DATABASE = {
    "Python": ["Python", "Python3"],
    "SQL": ["SQL", "Structured Query Language"],
    "MySQL": ["MySQL"],
    "PostgreSQL": ["PostgreSQL", "Postgres"],
    "SQLite": ["SQLite"],
    "Excel": ["Excel", "MS Excel"],
    "Power BI": ["Power BI", "PowerBI"],
    "Tableau": ["Tableau"],
    "Pandas": ["Pandas"],
    "NumPy": ["NumPy"],
    "Matplotlib": ["Matplotlib"],
    "Seaborn": ["Seaborn"],
    "Statistics": ["Statistics", "Statistical Analysis"],
    "Data Analysis": ["Data Analysis", "Data Analytics"],
    "Data Visualization": ["Data Visualization", "Data Visualisation"],
    "Data Cleaning": ["Data Cleaning", "Data Cleansing"],
    "Machine Learning": ["Machine Learning"],
    "Deep Learning": ["Deep Learning"],
    "Scikit-learn": ["Scikit-learn", "Sklearn"],
    "TensorFlow": ["TensorFlow"],
    "HTML": ["HTML", "HTML5"],
    "CSS": ["CSS", "CSS3"],
    "JavaScript": ["JavaScript"],
    "React": ["React", "ReactJS", "React.js"],
    "Django": ["Django"],
    "Flask": ["Flask"],
    "FastAPI": ["FastAPI"],
    "Java": ["Java"],
    "Git": ["Git"],
    "GitHub": ["GitHub"],
    "Docker": ["Docker"],
    "AWS": ["AWS", "Amazon Web Services"],
    "Azure": ["Azure"],
    "REST API": ["REST API", "RESTful API", "REST APIs"],
    "MongoDB": ["MongoDB"],
    "ETL": ["ETL", "Extract Transform Load"],
    "Communication": ["Communication"],
    "Problem Solving": ["Problem Solving", "Problem-solving"]
}

# ==========================================
# 4. LEARNING RECOMMENDATIONS
# ==========================================

LEARNING_PLAN = {
    "Python": "Practice functions, OOP and file handling.",
    "SQL": "Practice joins, subqueries and window functions.",
    "MySQL": "Create a database management project.",
    "Excel": "Learn Pivot Tables, XLOOKUP and dashboards.",
    "Power BI": "Learn Power Query, DAX and build a sales dashboard.",
    "Tableau": "Build an interactive business dashboard.",
    "Pandas": "Clean and analyze a real-world CSV dataset.",
    "NumPy": "Practice arrays and numerical operations.",
    "Matplotlib": "Create bar, line and scatter charts.",
    "Seaborn": "Create statistical data visualizations.",
    "Statistics": "Study mean, median, probability and correlation.",
    "Data Analysis": "Complete an exploratory data analysis project.",
    "Data Cleaning": "Handle missing values, duplicates and outliers.",
    "Data Visualization": "Create charts and communicate insights.",
    "Machine Learning": "Build a regression or classification model.",
    "HTML": "Create a structured personal portfolio website.",
    "CSS": "Learn Flexbox, Grid and responsive design.",
    "JavaScript": "Practice DOM manipulation and event handling.",
    "React": "Build a reusable component-based application.",
    "Django": "Create a CRUD web application.",
    "Flask": "Develop a small database-driven web application.",
    "FastAPI": "Build and test a REST API.",
    "Git": "Practice commits, branches and merging.",
    "GitHub": "Publish projects with professional README files.",
    "Docker": "Containerize a Python application.",
    "REST API": "Build GET, POST, PUT and DELETE endpoints.",
    "ETL": "Build a CSV-to-database data pipeline."
}

# ==========================================
# 5. RESUME TEXT EXTRACTION
# ==========================================

def extract_resume_text(uploaded_file):

    file_name = uploaded_file.name.lower()
    file_data = uploaded_file.getvalue()

    if file_name.endswith(".pdf"):

        with pymupdf.open(
            stream=file_data,
            filetype="pdf"
        ) as pdf:

            return "\n".join(
                page.get_text(sort=True)
                for page in pdf
            )

    elif file_name.endswith(".docx"):

        document = Document(BytesIO(file_data))

        content = [
            paragraph.text
            for paragraph in document.paragraphs
        ]

        # Extract text from tables also
        for table in document.tables:
            for row in table.rows:
                for cell in row.cells:
                    content.append(cell.text)

        return "\n".join(content)

    elif file_name.endswith(".txt"):

        return file_data.decode(
            "utf-8-sig",
            errors="replace"
        )

    return ""

# ==========================================
# 6. SMART SKILL DETECTION
# ==========================================

def detect_skills(text):

    detected_skills = set()

    for skill, aliases in SKILL_DATABASE.items():

        for alias in aliases:

            pattern = (
                r"(?<!\w)"
                + re.escape(alias).replace(
                    r"\ ", r"\s+"
                )
                + r"(?!\w)"
            )

            if re.search(
                pattern,
                text,
                re.IGNORECASE
            ):

                detected_skills.add(skill)
                break

    return detected_skills

# ==========================================
# 7. SKILL GAP ANALYSIS ENGINE
# ==========================================

def analyze_skills(resume_skills, job_skills):

    matched_skills = sorted(
        resume_skills.intersection(job_skills)
    )

    missing_skills = sorted(
        job_skills.difference(resume_skills)
    )

    additional_skills = sorted(
        resume_skills.difference(job_skills)
    )

    match_percentage = (
        len(matched_skills)
        / len(job_skills) * 100
        if job_skills else None
    )

    return (
        matched_skills,
        missing_skills,
        additional_skills,
        match_percentage
    )

# ==========================================
# 8. RESUME QUALITY CHECKER
# ==========================================

def check_resume_quality(text):

    checks = {
        "Email address": bool(
            re.search(
                r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}",
                text
            )
        ),

        "Phone number": bool(
            re.search(
                r"(?<!\d)(?:\+?\d{1,3}[\s-]?)?"
                r"(?:\(?\d{3}\)?[\s.-]?\d{3}"
                r"[\s.-]?\d{4}|\d{10})(?!\d)",
                text
            )
        ),

        "Education information": bool(
            re.search(
                r"\b(education|qualification|degree)\b",
                text,
                re.IGNORECASE
            )
        ),

        "Skills information": bool(
            re.search(
                r"\b(skills|technical skills)\b",
                text,
                re.IGNORECASE
            )
        ),

        "Projects information": bool(
            re.search(
                r"\bprojects?\b",
                text,
                re.IGNORECASE
            )
        ),

        "Experience or internship": bool(
            re.search(
                r"\b(experience|internship|intern)\b",
                text,
                re.IGNORECASE
            )
        ),

        "LinkedIn profile": bool(
            re.search(
                r"linkedin\.com",
                text,
                re.IGNORECASE
            )
        ),

        "GitHub profile": bool(
            re.search(
                r"github\.com",
                text,
                re.IGNORECASE
            )
        )
    }

    return checks

# ==========================================
# 9. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("📊 ResumeIQ")

    st.caption("Career Intelligence Platform")

    st.divider()

    st.subheader("How to use")

    st.markdown("""
    1. Upload your resume.
    2. Enter your target job role.
    3. Paste the job description.
    4. Review your skill gaps.
    5. Download your analysis.
    """)

    st.divider()

    st.metric(
        "Supported Skills",
        len(SKILL_DATABASE)
    )

    st.info(
        "This application uses keyword-based "
        "analysis, not an actual employer ATS."
    )

    st.caption(
        "Developed using Python, Streamlit and Pandas."
    )

# ==========================================
# 10. DASHBOARD HEADER
# ==========================================

st.title("ResumeIQ")

st.subheader(
    "Intelligent Resume Screening & Skill Gap Analyzer"
)

st.write(
    "Compare your resume with a target job, "
    "identify missing skills and build a "
    "personalized learning plan."
)

st.divider()

# ==========================================
# 11. USER INPUT SECTION
# ==========================================

left, right = st.columns(2)

with left:

    st.subheader("📄 Upload Resume")

    uploaded_file = st.file_uploader(
        "Choose your resume",
        type=["pdf", "docx", "txt"],
        help="Supported formats: PDF, DOCX and TXT"
    )

    if uploaded_file is not None:

        st.success("Resume uploaded successfully!")

        st.write("File:", uploaded_file.name)

        st.caption(
            f"Size: {uploaded_file.size / 1024:.2f} KB"
        )

with right:

    st.subheader("🎯 Target Job")

    job_role = st.text_input(
        "Enter job role",
        placeholder="Example: Data Analyst"
    )

    job_description = st.text_area(
        "Paste the job description",
        height=180,
        placeholder=(
            "We are looking for a candidate "
            "with Python, SQL, Excel, Power BI "
            "and data visualization skills."
        )
    )

# ==========================================
# 12. VALIDATE AND EXTRACT RESUME
# ==========================================

if uploaded_file is None:

    st.info("Upload your resume to get started.")
    st.stop()

if uploaded_file.size > 10 * 1024 * 1024:

    st.error("Please upload a file smaller than 10 MB.")
    st.stop()

try:

    resume_text = extract_resume_text(uploaded_file)

except Exception as error:

    st.error(f"Unable to read resume: {error}")
    st.stop()

if not resume_text.strip():

    st.warning(
        "No readable text found. Please upload "
        "a text-based PDF, DOCX or TXT file."
    )

    st.stop()

resume_skills = detect_skills(resume_text)

with st.expander("View Extracted Resume Text"):

    st.text_area(
        "Resume content",
        value=resume_text,
        height=250,
        disabled=True
    )

with st.expander("View Detected Resume Skills"):

    if resume_skills:

        st.success(
            ", ".join(sorted(resume_skills))
        )

    else:

        st.warning("No supported skills detected.")

if not job_description.strip():

    st.info(
        "Enter a job description to generate "
        "your skill gap analysis."
    )

    st.stop()

job_skills = detect_skills(job_description)

if not job_skills:

    st.warning(
        "No supported skills found in the "
        "job description. Please review the text."
    )

    st.stop()

# ==========================================
# 13. PERFORM ANALYSIS
# ==========================================

(
    matched_skills,
    missing_skills,
    additional_skills,
    match_percentage

) = analyze_skills(resume_skills, job_skills)

st.divider()

st.header("📊 Analysis Overview")

if job_role.strip():
    st.write("Target position:", job_role)

# ==========================================
# 14. KPI METRICS
# ==========================================

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Skill Match",
        f"{match_percentage:.1f}%"
    )

with col2:

    st.metric(
        "Job Skills Detected",
        len(job_skills)
    )

with col3:

    st.metric(
        "Matched Skills",
        len(matched_skills)
    )

with col4:

    st.metric(
        "Missing Skills",
        len(missing_skills)
    )

st.progress(match_percentage / 100)

st.caption(
    "This score measures coverage of detected "
    "job skills, not hiring probability."
)

# ==========================================
# 15. MATCH FEEDBACK
# ==========================================

if match_percentage == 100:

    st.success(
        "Excellent skill coverage! All detected "
        "job skills appear in your resume."
    )

elif match_percentage >= 75:

    st.success(
        "Strong skill coverage. Focus on the "
        "remaining skill gaps."
    )

elif match_percentage >= 50:

    st.warning(
        "Moderate skill coverage. Improve your "
        "missing skills to strengthen your profile."
    )

else:

    st.warning(
        "Limited skill coverage. Focus on "
        "developing the relevant technical skills."
    )

# ==========================================
# 16. DASHBOARD TABS
# ==========================================

tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Overview",
    "🧩 Skill Comparison",
    "🎓 Learning Roadmap",
    "📋 Resume Review"
])

# ==========================================
# 17. CHARTS
# ==========================================

with tab1:

    chart_df = pd.DataFrame({

        "Skill Status": [
            "Matched Skills",
            "Missing Skills"
        ],

        "Count": [
            len(matched_skills),
            len(missing_skills)
        ]

    })

    chart_left, chart_right = st.columns(2)

    with chart_left:

        st.subheader("Skill Match Distribution")

        st.vega_lite_chart(
            chart_df,
            {
                "mark": {
                    "type": "arc",
                    "innerRadius": 65,
                    "outerRadius": 110
                },

                "encoding": {

                    "theta": {
                        "field": "Count",
                        "type": "quantitative"
                    },

                    "color": {
                        "field": "Skill Status",
                        "type": "nominal",
                        "scale": {
                            "domain": [
                                "Matched Skills",
                                "Missing Skills"
                            ],
                            "range": [
                                "#22C55E",
                                "#F59E0B"
                            ]
                        }
                    },

                    "tooltip": [
                        {"field": "Skill Status"},
                        {"field": "Count"}
                    ]
                },

                "height": 300,

                "view": {"stroke": None}
            },
            width="stretch"
        )

    with chart_right:

        st.subheader("Skill Comparison Chart")

        st.bar_chart(
            chart_df,
            x="Skill Status",
            y="Count",
            color="#8B5CF6",
            height=300
        )

# ==========================================
# 18. DETAILED SKILL COMPARISON
# ==========================================

with tab2:

    c1, c2, c3 = st.columns(3)

    with c1:

        st.subheader("✅ Matched Skills")

        for skill in matched_skills:
            st.success(skill)

        if not matched_skills:
            st.info("No matched skills.")

    with c2:

        st.subheader("⚠️ Missing Skills")

        for skill in missing_skills:
            st.warning(skill)

        if not missing_skills:
            st.success("No missing skills!")

    with c3:

        st.subheader("💡 Additional Skills")

        for skill in additional_skills:
            st.info(skill)

        if not additional_skills:
            st.caption("No additional skills detected.")

    st.divider()

    comparison_df = pd.DataFrame([

        {
            "Skill": skill,

            "Status": (
                "Matched"
                if skill in resume_skills
                else "Missing"
            )
        }

        for skill in sorted(job_skills)

    ])

    st.subheader("Detailed Skill Report")

    st.dataframe(
        comparison_df,
        width="stretch",
        hide_index=True
    )

# ==========================================
# 19. PERSONALIZED LEARNING ROADMAP
# ==========================================

with tab3:

    st.subheader("Your Skill Development Plan")

    st.write(
        "Recommended practice activities based "
        "on your missing skills."
    )

    if missing_skills:

        for index, skill in enumerate(
            missing_skills, start=1
        ):

            with st.container(border=True):

                st.markdown(
                    f"### {index}. {skill}"
                )

                recommendation = LEARNING_PLAN.get(
                    skill,
                    f"Study the fundamentals of {skill} "
                    "and complete a practical project."
                )

                st.write(recommendation)

                st.caption(
                    "Goal: Build practical knowledge "
                    "and demonstrate it in your portfolio."
                )

    else:

        st.success(
            "All detected job skills are covered. "
            "Focus on interview preparation."
        )

# ==========================================
# 20. RESUME QUALITY REVIEW
# ==========================================

with tab4:

    st.subheader("Resume Structure Checklist")

    quality_checks = check_resume_quality(
        resume_text
    )

    completed_checks = sum(
        quality_checks.values()
    )

    st.metric(
        "Checklist Coverage",
        f"{completed_checks}/{len(quality_checks)}"
    )

    for check, status in quality_checks.items():

        if status:

            st.success(f"✓ {check} detected")

        else:

            st.info(f"Consider reviewing: {check}")

    st.divider()

    st.subheader("Resume Improvement Tips")

    st.markdown("""
    - Use clear and consistent section headings.
    - Highlight relevant technical projects.
    - Add measurable achievements where possible.
    - Include genuine skills relevant to the job.
    - Avoid unnecessary graphics and complex layouts.
    - Keep your contact information up to date.
    """)

    st.caption(
        "These are automated checks, not a complete "
        "assessment of resume quality."
    )

# ==========================================
# 21. GENERATE DOWNLOADABLE REPORT
# ==========================================

st.divider()

st.header("📥 Download Analysis Report")

report = f"""
========================================
         RESUMEIQ ANALYSIS REPORT
========================================

Generated: {datetime.now():%d-%m-%Y %H:%M}
Resume: {uploaded_file.name}
Target Role: {job_role or "Not specified"}

SKILL MATCH SUMMARY
----------------------------------------
Skill Match: {match_percentage:.1f}%
Detected Job Skills: {len(job_skills)}
Matched Skills: {len(matched_skills)}
Missing Skills: {len(missing_skills)}

JOB SKILLS DETECTED
----------------------------------------
{", ".join(sorted(job_skills))}

MATCHED SKILLS
----------------------------------------
{", ".join(matched_skills) or "None"}

MISSING SKILLS
----------------------------------------
{", ".join(missing_skills) or "None"}

ADDITIONAL SKILLS
----------------------------------------
{", ".join(additional_skills) or "None"}

LEARNING RECOMMENDATIONS
----------------------------------------
"""

for skill in missing_skills:

    report += (
        f"\n{skill}: "
        + LEARNING_PLAN.get(
            skill,
            f"Learn {skill} through practical projects."
        )
        + "\n"
    )

report += """
========================================
Generated by ResumeIQ

Note: This is a keyword-based skill
coverage analysis, not an employer ATS score.
========================================
"""

download1, download2 = st.columns(2)

with download1:

    st.download_button(
        label="📄 Download TXT Report",
        data=report,
        file_name="ResumeIQ_Report.txt",
        mime="text/plain"
    )

with download2:

    st.download_button(
        label="📊 Download CSV Report",
        data=comparison_df.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="ResumeIQ_Skill_Analysis.csv",
        mime="text/csv"
    )

# ==========================================
# 22. FOOTER
# ==========================================

st.divider()

st.caption(
    "ResumeIQ | Career Intelligence Dashboard "
    "| Developed by Sumit Bhalerao"
)
