try:
    import pytesseract
except ImportError:
    pytesseract = None

try:
    import cv2
except ImportError:
    cv2 = None


def extract_text_from_image(image_path):
    """
    Extract text from an image using Tesseract OCR.
    """
    if pytesseract is None:
        raise ImportError(
            "pytesseract is required. "
            "Install it using: pip install pytesseract"
        )

    if cv2 is None:
        raise ImportError(
            "opencv-python is required. "
            "Install it using: pip install opencv-python"
        )

    img = cv2.imread(image_path)

    if img is None:
        raise FileNotFoundError(
            f"Could not read image: {image_path}"
        )

    text = pytesseract.image_to_string(img)
    return text