import docx
from pypdf import PdfReader


def extract_text_from_uploaded_file(file):
    """
    Reads PDF, DOCX, or TXT file and extracts text.
    Compatible with Python 3.13 and avoids pdfplumber.
    """

    filename = file.name.lower()

    if filename.endswith(".pdf"):
        return extract_text_from_pdf(file)

    elif filename.endswith(".docx"):
        return extract_text_from_docx(file)

    elif filename.endswith(".txt"):
        return file.read().decode("utf-8", errors="ignore")

    else:
        return ""
    

def extract_text_from_pdf(file):
    """Extract text from a PDF using pypdf."""
    reader = PdfReader(file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


def extract_text_from_docx(file):
    """Extract text from a DOCX file using python-docx."""
    doc = docx.Document(file)
    text = "\n".join([para.text for para in doc.paragraphs])
    return text
