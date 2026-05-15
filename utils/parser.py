import pdfplumber
from docx import Document

def extract_text_from_pdf(pdf_file):
    text = ""

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text()

            if extracted:
                text += extracted + "\n"

    return text


def extract_text_from_docx(docx_file):
    doc = Document(docx_file)

    text = "\n".join([para.text for para in doc.paragraphs])

    return text