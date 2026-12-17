import streamlit as st

def render_results(result):
    st.subheader("📊 Resume Analysis Results")
    score = result["match_percentage"]
    st.metric("Estimated skill match", f"{score}%")
    st.progress(score / 100)

    left, right = st.columns(2)
    with left:
        st.markdown("#### ✅ Matched skills")
        if result["matched_skills"]:
            for skill in result["matched_skills"]:
                st.success(skill)
        else:
            st.info("No matching skills found from the supported skill list.")
    with right:
        st.markdown("#### 🎯 Skills to improve")
        if result["missing_skills"]:
            for skill in result["missing_skills"]:
                st.warning(skill)
        else:
            st.success("All detected job skills are present in the resume!")

    with st.expander("Skills detected in your resume"):
        st.write(", ".join(result["resume_skills"]) or "No supported skills detected.")
    with st.expander("Skills detected in the job description"):
        st.write(", ".join(result["job_skills"]) or "No supported skills detected.")

    st.markdown("#### 💡 Suggestions")
    if result["suggestions"]:
        for item in result["suggestions"]:
            st.write(f"- {item}")
    else:
        st.write("Keep your resume clear, relevant, and supported by project examples.")
