try:
    import pdfplumber
except ImportError:
    raise ImportError("pdfplumber is required. Install it using: pip install pdfplumber")


def extract_text_from_pdf(file_path, max_pages=10):
    """
    Extract text from PDF - primarily supports text-based PDFs.
    Image-based (scanned) PDFs will return empty text.
    """
    text = ""
    
    try:
        with pdfplumber.open(file_path) as pdf:
            pages = pdf.pages[:max_pages]
            for page in pages:
                content = page.extract_text()
                if content:
                    text += content + "\n"
    except Exception as e:
        print(f"PDF extraction failed: {str(e)}")
    
    return text.strip()
