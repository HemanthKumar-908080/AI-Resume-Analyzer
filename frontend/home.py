import streamlit as st

def render_home():
    st.markdown("""
    <div class="hero">
      <h1>📄 AI Resume Analyzer</h1>
      <p>Compare your resume with a job description, discover matching skills, and find areas to improve.</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("**How it works:** Upload a PDF resume → paste a job description → view your skill match and suggestions.")
