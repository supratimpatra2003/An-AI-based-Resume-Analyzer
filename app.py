import streamlit as st
from parser import extract_text
from matcher import get_similarity as semantic_similarity
from utils import clean_text
from skill_module import skill_gap

st.set_page_config(page_title="AI Resume Analyzer", layout="centered")

st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_desc = st.text_area("Paste Job Description")

if uploaded_file and job_desc:
    resume_text = extract_text(uploaded_file)

    clean_resume = clean_text(resume_text)
    clean_job = clean_text(job_desc)

    score = semantic_similarity(clean_resume, clean_job)
    matched, missing = skill_gap(clean_resume, clean_job)

    st.success(f"Match Score: {round(score*100, 2)}%")
    st.write("✅ Matched Skills:", matched)
    st.write("❌ Missing Skills:", missing)
