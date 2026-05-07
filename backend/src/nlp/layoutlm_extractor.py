from PIL import Image
import torch

# Lazy-loaded model references
_processor = None
_model = None


def _load_model():
    """Lazy-load LayoutLM model and processor."""
    global _processor, _model

    if _processor is None or _model is None:
        from transformers import (
            LayoutLMv2Processor,
            LayoutLMv2ForTokenClassification
        )

        _processor = LayoutLMv2Processor.from_pretrained(
            "microsoft/layoutlmv2-base-uncased"
        )

        _model = LayoutLMv2ForTokenClassification.from_pretrained(
            "microsoft/layoutlmv2-base-uncased"
        )

    return _processor, _model


# ---------------------------------------------------
# Extract Information
# ---------------------------------------------------

def extract_layoutlm_entities(image_path):
    """
    Extract entities from a document image
    using LayoutLMv2.
    """
    try:
        import pytesseract
    except ImportError:
        return [{
            "token": "[ERROR]",
            "label": "pytesseract not installed"
        }]

    processor, model = _load_model()

    # Open image
    image = Image.open(image_path).convert("RGB")

    # OCR Extraction
    ocr_data = pytesseract.image_to_data(
        image,
        output_type=pytesseract.Output.DICT
    )

    words = []
    boxes = []

    n = len(ocr_data["text"])

    for i in range(n):

        word = ocr_data["text"][i].strip()

        if word != "":

            words.append(word)

            x = ocr_data["left"][i]
            y = ocr_data["top"][i]
            w = ocr_data["width"][i]
            h = ocr_data["height"][i]

            box = [
                x,
                y,
                x + w,
                y + h
            ]

            boxes.append(box)

    if not words:
        return []

    # Encoding
    encoding = processor(
        image,
        words,
        boxes=boxes,
        return_tensors="pt",
        truncation=True,
        padding="max_length"
    )

    # Prediction
    with torch.no_grad():

        outputs = model(**encoding)

    logits = outputs.logits

    predictions = logits.argmax(-1).squeeze().tolist()

    tokens = processor.tokenizer.convert_ids_to_tokens(
        encoding["input_ids"][0]
    )

    results = []

    for token, pred in zip(tokens, predictions):

        results.append({
            "token": token,
            "label": int(pred)
        })

    return results