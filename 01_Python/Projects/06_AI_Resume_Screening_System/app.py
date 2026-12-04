"""
AI-Powered Resume Screening System (Streamlit Web Application)
Matches the full architecture and feature specification in CDLC (4).pdf.
Run with: streamlit run app.py
"""

import pandas as pd
import streamlit as st

from candidate_info import extract_candidate_info
from matcher import calculate_match
from resume_parser import parse_resume
from score_category import categorize_score

st.set_page_config(page_title="AI-Powered Resume Screening System", page_icon="📄", layout="wide")

st.title("📄 AI-Powered Resume Screening System")
st.caption("Upload multiple PDF/DOCX resumes, enter a Job Description, and automatically rank & shortlist candidates.")

with st.sidebar:
    st.header("Screening Settings")
    shortlist_cut = st.slider("Shortlist Threshold (%)", 50, 95, 75)
    review_cut = st.slider("Review Required Threshold (%)", 25, shortlist_cut - 5, 50)
    status_filter = st.multiselect(
        "Filter by Status",
        options=["Shortlisted", "Review Required", "Rejected"],
        default=["Shortlisted", "Review Required", "Rejected"],
    )

default_jd = (
    "We are looking for a Python Developer with knowledge of SQL, Machine Learning, "
    "Streamlit, Django, Pandas, and API development."
)
job_description = st.text_area("Job Description", value=default_jd, height=130)

uploaded_files = st.file_uploader(
    "Upload Resumes (PDF or DOCX)",
    type=["pdf", "docx"],
    accept_multiple_files=True,
)

if st.button("Screen & Rank Resumes", type="primary"):
    if not uploaded_files:
        st.warning("Please upload at least one PDF or DOCX resume.")
    elif not job_description.strip():
        st.warning("Please enter a Job Description.")
    else:
        results = []
        previews = {}

        for file in uploaded_files:
            try:
                text = parse_resume(file, filename=file.name)
                info = extract_candidate_info(text, filename=file.name)
                match = calculate_match(text, job_description)
                status = categorize_score(match["match_score"], shortlist_cut, review_cut)

                results.append({
                    "Candidate": info["name"],
                    "Email": info["email"],
                    "Phone": info["phone"],
                    "Match Score (%)": match["match_score"],
                    "Status": status,
                    "Matched Skills": ", ".join(match["matched_skills"]) or "None",
                    "Missing Skills": ", ".join(match["missing_skills"]) or "None",
                    "File": file.name,
                })
                previews[info["name"]] = text
            except Exception as exc:
                st.error(f"Could not process {file.name}: {exc}")

        if results:
            df = pd.DataFrame(results).sort_values(by="Match Score (%)", ascending=False).reset_index(drop=True)
            df.index += 1
            df.index.name = "Rank"

            st.session_state["screening_df"] = df
            st.session_state["resume_previews"] = previews

if "screening_df" in st.session_state:
    df = st.session_state["screening_df"]
    filtered_df = df[df["Status"].isin(status_filter)]

    # Dashboard Analytics (Module 6.5)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Resumes", len(df))
    c2.metric("Shortlisted", int((df["Status"] == "Shortlisted").sum()))
    c3.metric("Rejected", int((df["Status"] == "Rejected").sum()))
    best_row = df.iloc[0]
    c4.metric("Best Match", f"{best_row['Candidate']} ({best_row['Match Score (%)']}%)")

    st.subheader("Candidate Ranking Table")
    st.dataframe(filtered_df, use_container_width=True)

    csv_data = filtered_df.to_csv(index=True).encode("utf-8")
    st.download_button(
        label="⬇️ Download Screening Report (CSV)",
        data=csv_data,
        file_name="resume_screening_report.csv",
        mime="text/csv",
    )

    st.subheader("Resume Preview")
    selected_candidate = st.selectbox("Select Candidate to Preview", options=df["Candidate"].tolist())
    st.text_area("Extracted Resume Text", value=st.session_state["resume_previews"][selected_candidate], height=220)
