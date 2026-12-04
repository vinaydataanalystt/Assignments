"""
Module 6.1: Resume Parser Module
Extracts text content from uploaded PDF and DOCX resumes.
"""

import io
import docx


def extract_text_from_pdf(file_obj) -> str:
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        from pypdf import PdfReader

    reader = PdfReader(file_obj)
    pages_text = []
    for page in reader.pages:
        text = page.extract_text() or ""
        pages_text.append(text)
    return "\n".join(pages_text).strip()


def extract_text_from_docx(file_obj) -> str:
    document = docx.Document(file_obj)
    parts = [p.text for p in document.paragraphs if p.text.strip()]
    for table in document.tables:
        for row in table.rows:
            row_text = " | ".join(cell.text.strip() for cell in row.cells if cell.text.strip())
            if row_text:
                parts.append(row_text)
    return "\n".join(parts).strip()


def parse_resume(uploaded_file, filename: str = None) -> str:
    """Accepts a Streamlit UploadedFile, file-like object, or file path."""
    if isinstance(uploaded_file, str):
        fname = uploaded_file.lower()
        with open(uploaded_file, "rb") as f:
            data = io.BytesIO(f.read())
    else:
        fname = (filename or getattr(uploaded_file, "name", "")).lower()
        data = io.BytesIO(uploaded_file.getvalue()) if hasattr(uploaded_file, "getvalue") else uploaded_file

    if fname.endswith(".pdf"):
        return extract_text_from_pdf(data)
    elif fname.endswith(".docx"):
        return extract_text_from_docx(data)
    else:
        raise ValueError(f"Unsupported file format: {fname}. Please upload PDF or DOCX.")
