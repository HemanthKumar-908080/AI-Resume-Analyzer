from pypdf import PdfReader

def extract_text_from_pdf(pdf_file):
    """Extract selectable text from an uploaded PDF file."""
    reader = PdfReader(pdf_file)
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return "\n".join(pages)
