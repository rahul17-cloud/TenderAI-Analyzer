try:
    import pdfplumber
except ImportError:
    raise ImportError("pdfplumber is required. Install it using: pip install pdfplumber")

def extract_text_from_pdf(file_path, max_pages=10):
    text = ""
    
    with pdfplumber.open(file_path) as pdf:
        # Limit pages to prevent hang on complex PDFs
        pages = pdf.pages[:max_pages]
        for page in pages:
            content = page.extract_text()
            if content:
                text += content + "\n"
    
    return text.strip()