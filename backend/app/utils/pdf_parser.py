import re
from pypdf import PdfReader

def clean_text(text: str) -> str:

    text = re.sub(r'\s+', ' ', text)

    return text.strip()

def extract_text_from_pdf(file_path: str) -> str:

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    text = clean_text(text)
    return text