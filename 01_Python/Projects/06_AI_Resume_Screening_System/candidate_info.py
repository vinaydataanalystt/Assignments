"""
Module 6.4: Candidate Information Module
Extracts Candidate Name, Email Address, and Phone Number using Regex.
"""

import re

EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
PHONE_REGEX = r"(?:\+?91[\s-]?)?[6-9]\d{9}|(?:\+?\d{1,3}[\s-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}"


def extract_email(text: str) -> str:
    match = re.search(EMAIL_REGEX, text)
    return match.group(0) if match else "Not Found"


def extract_phone(text: str) -> str:
    match = re.search(PHONE_REGEX, text)
    return match.group(0).strip() if match else "Not Found"


def extract_name(text: str, fallback_filename: str = "Unknown Candidate") -> str:
    for line in text.splitlines():
        clean = line.strip()
        if not clean:
            continue
        if any(k in clean.lower() for k in ["resume", "curriculum vitae", "cv", "@", "http"]):
            continue
        if 2 <= len(clean.split()) <= 4 and all(part.replace(".", "").isalpha() for part in clean.split()):
            return clean
    return fallback_filename.rsplit(".", 1)[0].replace("_", " ").title()


def extract_candidate_info(text: str, filename: str = "Unknown") -> dict:
    return {
        "name": extract_name(text, filename),
        "email": extract_email(text),
        "phone": extract_phone(text),
    }
