from src.nlp.semantic_matcher import batch_match_criteria


def match(criteria, bidder_text):
    """
    Match a list of criterion strings against
    the bidder text using semantic similarity.
    Uses batch processing for maximum efficiency.

    Args:
        criteria (list): List of criterion strings
        bidder_text (str): The bidder document text

    Returns:
        list: List of match result dicts
    """

    if not criteria:
        return []

    print("Starting semantic matching with batch processing...")
    
    results = batch_match_criteria(criteria, bidder_text)

    print(f"Matching complete. Found {len(results)} matches.")

    return results
