
from pathlib import Path
from pypdf import PdfReader
from docx import Document


def extract_text_from_pdf(file_path):
    """Extract text from a PDF resume."""

    reader = PdfReader(file_path)
    text = []

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text.append(page_text)

    return "\n".join(text).strip()


def extract_text_from_docx(file_path):
    """Extract text from a DOCX resume."""

    document = Document(file_path)
    text = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            text.append(paragraph.text)

    return "\n".join(text).strip()


def extract_resume_text(file_path):
    """Extract resume text with validation and error handling."""

    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError("Resume file not found.")

    if file_path.stat().st_size == 0:
        raise ValueError("Resume file is empty.")

    extension = file_path.suffix.lower()

    if extension not in (".pdf", ".docx"):
        raise ValueError("Unsupported file format. Use PDF or DOCX.")

    try:
        if extension == ".pdf":
            text = extract_text_from_pdf(file_path)
        else:
            text = extract_text_from_docx(file_path)

    except Exception as error:
        raise ValueError(f"Unable to read resume: {error}") from error

    if not text.strip():
        raise ValueError("No readable text found in the resume.")

    return text
