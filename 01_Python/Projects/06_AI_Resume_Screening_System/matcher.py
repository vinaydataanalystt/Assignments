"""
Module 6.3: Matching Engine Module
Compares resume content with the job description and calculates match percentage,
matched skills, and missing skills.
"""

from skills_extractor import extract_skills


def calculate_match(resume_text: str, job_description: str) -> dict:
    jd_skills = extract_skills(job_description)
    resume_skills = extract_skills(resume_text)

    jd_set = set(jd_skills)
    res_set = set(resume_skills)

    matched = sorted(jd_set & res_set)
    missing = sorted(jd_set - res_set)

    if jd_set:
        score = round((len(matched) / len(jd_set)) * 100, 1)
    else:
        # Fallback keyword overlap if JD contains no cataloged skills
        jd_words = {w.lower() for w in job_description.split() if len(w) > 3}
        res_words = {w.lower() for w in resume_text.split() if len(w) > 3}
        score = round((len(jd_words & res_words) / max(len(jd_words), 1)) * 100, 1)

    return {
        "match_score": score,
        "resume_skills": resume_skills,
        "matched_skills": matched,
        "missing_skills": missing,
    }
