import os
os.environ["HF_HOME"] = "./hf_cache"

import streamlit as st
from modules.parser import extract_text
from modules.matcher import compute_score
from modules.skills import extract_skills
from modules.report import generate_pdf

st.set_page_config(page_title="SmartResume AI")

st.title("SmartResume AI - Advanced Analyzer")

resume_file = st.file_uploader("Upload Resume (PDF)")
jd_text = st.text_area("Paste Job Description")

if st.button("Analyze"):
    if resume_file and jd_text:
        with open("temp.pdf", "wb") as f:
            f.write(resume_file.read())

        resume_text = extract_text("temp.pdf")

        score, similarity, coverage = compute_score(resume_text, jd_text)

        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(jd_text)

        missing = jd_skills - resume_skills
        matched = jd_skills & resume_skills

        st.subheader(f"Match Score: {score}%")
        st.write("Similarity:", round(similarity*100,2), "%")
        st.write("Skill Coverage:", round(coverage*100,2), "%")

        st.write("### Matched Skills:", list(matched))
        st.write("### Missing Skills:", list(missing))

        pdf_path = generate_pdf(score, matched, missing)

        with open(pdf_path, "rb") as f:
            st.download_button("Download Report", f, file_name="report.pdf")
    else:
        st.error("Upload resume and enter job description")
