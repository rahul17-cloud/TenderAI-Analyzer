from transformers import pipeline

# Lazy-loaded pipeline reference
_ner_pipeline = None


def _load_pipeline():
    """Lazy-load the NER pipeline."""
    global _ner_pipeline
    if _ner_pipeline is None:
        _ner_pipeline = pipeline(
            "ner",
            model="dslim/bert-base-NER",
            aggregation_strategy="simple"
        )
    return _ner_pipeline


def extract_entities(text):
    """
    Extract named entities from text using
    a pretrained BERT NER model.
    """
    ner = _load_pipeline()

    entities = ner(text)

    extracted = []

    for entity in entities:

        extracted.append({
            "text": entity["word"],
            "label": entity["entity_group"],
            "score": round(entity["score"], 3)
        })

    return extracted
