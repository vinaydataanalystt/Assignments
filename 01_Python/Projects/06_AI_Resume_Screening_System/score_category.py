"""
Score Categorization Module
Classifies candidates into Shortlisted, Review Required, or Rejected based on match score.
"""


def categorize_score(score: float, shortlist_threshold: float = 75.0, review_threshold: float = 50.0) -> str:
    if score >= shortlist_threshold:
        return "Shortlisted"
    elif score >= review_threshold:
        return "Review Required"
    return "Rejected"
