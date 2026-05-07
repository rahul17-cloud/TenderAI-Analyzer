from sentence_transformers import SentenceTransformer, util

# Lazy-loaded model reference
_model = None


def _load_model():
    """Lazy-load the SBERT model."""
    global _model
    if _model is None:
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model


def semantic_similarity(text1, text2, embedding2=None):
    """
    Computes semantic similarity between two texts.
    Returns similarity score between 0 and 1.
    """
    model = _load_model()

    embedding1 = model.encode(text1, convert_to_tensor=True)
    
    if embedding2 is None:
        embedding2 = model.encode(text2, convert_to_tensor=True)

    similarity = util.cos_sim(embedding1, embedding2)

    return similarity.item()


def criterion_match(criterion, bidder_text, threshold=0.60, bidder_embedding=None):
    """
    Checks whether a criterion semantically exists
    in bidder text.
    """

    score = semantic_similarity(criterion, bidder_text, embedding2=bidder_embedding)

    if score >= threshold:
        return {
            "criterion": criterion,
            "status": "PASS",
            "confidence": round(score, 3)
        }

    else:
        return {
            "criterion": criterion,
            "status": "FAIL",
            "confidence": round(score, 3)
        }