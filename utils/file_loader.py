import fitz  # PyMuPDF

def load_faq_text(pdf_path: str) -> str:
    """Extract raw text from all pages of a given PDF file."""
    doc = fitz.open(pdf_path)
    combined_text = ""
    for page in doc:
        combined_text += page.get_text()
    doc.close()
    return combined_text
