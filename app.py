import streamlit as st
from frontend.home import render_home
from frontend.results import render_results
from backend.pdf_reader import extract_text_from_pdf
from backend.skill_extractor import extract_skills
from backend.resume_matcher import compare_skills
from backend.recommendations import make_recommendations
from database.database import init_db, save_analysis, get_recent_analyses

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
init_db()

st.markdown("""
<style>
.block-container {padding-top: 2rem; max-width: 1150px;}
.hero {padding: 1.5rem 1.8rem; border-radius: 16px; background: linear-gradient(120deg,#172554,#2563eb); color: white; margin-bottom: 1rem;}
.hero h1 {color:white; margin:0;}
.hero p {color:#dbeafe; margin:.4rem 0 0 0;}
</style>
""", unsafe_allow_html=True)

render_home()
st.divider()

col1, col2 = st.columns(2)
with col1:
    resume_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
with col2:
    job_title = st.text_input("Target job title (optional)", placeholder="e.g. Python Developer")

job_description = st.text_area(
    "Paste the job description",
    height=220,
    placeholder="Paste the job responsibilities and required skills here..."
)

if st.button("🔍 Analyze Resume", type="primary", use_container_width=True):
    if resume_file is None:
        st.error("Please upload a PDF resume.")
    elif not job_description.strip():
        st.error("Please paste a job description.")
    else:
        with st.spinner("Reading and analyzing your resume..."):
            try:
                resume_text = extract_text_from_pdf(resume_file)
                if len(resume_text.strip()) < 30:
                    st.error("Could not extract enough text. Please use a text-based PDF, not a scanned image.")
                else:
                    resume_skills = extract_skills(resume_text)
                    job_skills = extract_skills(job_description)
                    result = compare_skills(resume_skills, job_skills)
                    suggestions = make_recommendations(result["missing_skills"])
                    result["suggestions"] = suggestions
                    result["resume_skills"] = resume_skills
                    result["job_skills"] = job_skills
                    result["job_title"] = job_title
                    save_analysis(resume_file.name, job_title, result)
                    st.session_state["latest_result"] = result
            except Exception as exc:
                st.error(f"Analysis failed: {exc}")

if st.session_state.get("latest_result"):
    render_results(st.session_state["latest_result"])

with st.expander("📚 Recent analysis history"):
    history = get_recent_analyses()
    if history:
        st.dataframe(history, use_container_width=True, hide_index=True)
    else:
        st.caption("No analyses saved yet.")

st.caption("Note: This is an educational skill-matching estimate, not an official ATS score or a hiring decision.")
