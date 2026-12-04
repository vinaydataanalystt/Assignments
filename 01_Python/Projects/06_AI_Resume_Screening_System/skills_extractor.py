"""
Module 6.2: Skill Extraction Module
Identifies technical skills present in resumes and job descriptions.
"""

import re

SKILLS_DB = [
    "Python", "SQL", "Machine Learning", "Deep Learning", "NLP", "Streamlit",
    "Django", "Flask", "FastAPI", "Pandas", "NumPy", "Matplotlib", "Seaborn",
    "Scikit-Learn", "TensorFlow", "PyTorch", "Power BI", "Tableau", "Excel",
    "DAX", "API Development", "REST API", "Git", "GitHub", "Docker", "AWS",
    "Azure", "GCP", "Java", "C++", "JavaScript", "HTML", "CSS", "React",
    "MongoDB", "PostgreSQL", "MySQL", "SQLite", "FAISS", "LangChain", "RAG",
    "Data Analysis", "Data Visualization", "Statistics", "Feature Engineering",
]


def extract_skills(text: str, custom_skills: list = None) -> list:
    """Return a sorted list of unique technical skills detected in text."""
    if not text:
        return []
    text_lower = text.lower()
    skill_pool = list(dict.fromkeys(SKILLS_DB + (custom_skills or [])))

    found = []
    for skill in skill_pool:
        pattern = r"(?<![a-zA-Z0-9])" + re.escape(skill.lower()) + r"(?![a-zA-Z0-9])"
        if re.search(pattern, text_lower):
            found.append(skill)
    return sorted(found)
