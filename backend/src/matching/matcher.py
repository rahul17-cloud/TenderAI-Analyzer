from src.nlp.semantic_matcher import criterion_match, _load_model


def match(criteria, bidder_text):
    """
    Match a list of criterion strings against
    the bidder text using semantic similarity.

    Args:
        criteria (list): List of criterion strings
        bidder_text (str): The bidder document text

    Returns:
        list: List of match result dicts
    """

    results = []
    
    if not criteria:
        return []

    # Pre-calculate bidder embedding once
    print("Pre-calculating bidder embedding...")
    model = _load_model()
    bidder_embedding = model.encode(bidder_text, convert_to_tensor=True)
    print("Bidder embedding complete.")

    for criterion_text in criteria:

        result = criterion_match(
            criterion_text,
            bidder_text,
            bidder_embedding=bidder_embedding
        )

        # Add evidence snippet
        result["evidence"] = bidder_text[:300]

        results.append(result)

    return results