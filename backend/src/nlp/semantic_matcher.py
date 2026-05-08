from sentence_transformers import SentenceTransformer, util
import re

# Lazy-loaded model reference
_model = None


def _load_model():
    """Lazy-load the SBERT model."""
    global _model
    if _model is None:
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model


def split_into_chunks(text, chunk_size=2):
    """
    Split text into chunks of sentences.
    """
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    sentences = [s.strip() for s in sentences if s.strip()]
    
    chunks = []
    for i in range(0, len(sentences), chunk_size):
        chunk = ' '.join(sentences[i:i+chunk_size])
        chunks.append(chunk)
    return chunks


def batch_match_criteria(criteria_list, bidder_text, threshold=0.50):
    """
    Batch process multiple criteria against bidder text for maximum efficiency.
    Encodes all criteria and bidder chunks once, then computes all similarities.
    """
    model = _load_model()
    
    # Split bidder text into chunks once
    chunks = split_into_chunks(bidder_text)
    
    if not chunks:
        results = []
        for criterion in criteria_list:
            results.append({
                "criterion": criterion,
                "status": "FAIL",
                "confidence": 0.0,
                "evidence": ""
            })
        return results
    
    # Encode all criteria in one batch
    criteria_embeddings = model.encode(criteria_list, convert_to_tensor=True, show_progress_bar=False)
    
    # Encode all bidder chunks in one batch
    chunk_embeddings = model.encode(chunks, convert_to_tensor=True, show_progress_bar=False)
    
    # Compute all similarities at once
    similarity_matrix = util.cos_sim(criteria_embeddings, chunk_embeddings)
    
    # Process results
    results = []
    for i, criterion in enumerate(criteria_list):
        similarities = similarity_matrix[i]
        max_score = similarities.max().item()
        best_idx = similarities.argmax().item()
        evidence = chunks[best_idx]
        
        if max_score >= threshold:
            results.append({
                "criterion": criterion,
                "status": "PASS",
                "confidence": round(max_score, 3),
                "evidence": evidence
            })
        else:
            results.append({
                "criterion": criterion,
                "status": "FAIL",
                "confidence": round(max_score, 3),
                "evidence": evidence
            })
    
    return results


def criterion_match(criterion, bidder_text, threshold=0.50):
    """
    Checks whether a criterion semantically exists in bidder text.
    Kept for backward compatibility.
    """
    chunks = split_into_chunks(bidder_text)
    
    if not chunks:
        return {
            "criterion": criterion,
            "status": "FAIL",
            "confidence": 0.0,
            "evidence": ""
        }

    model = _load_model()
    embedding1 = model.encode(criterion, convert_to_tensor=True, show_progress_bar=False)
    embeddings2 = model.encode(chunks, convert_to_tensor=True, show_progress_bar=False)
    similarities = util.cos_sim(embedding1, embeddings2)[0]
    max_score = similarities.max().item()
    best_idx = similarities.argmax().item()
    evidence = chunks[best_idx]

    if max_score >= threshold:
        return {
            "criterion": criterion,
            "status": "PASS",
            "confidence": round(max_score, 3),
            "evidence": evidence
        }
    else:
        return {
            "criterion": criterion,
            "status": "FAIL",
            "confidence": round(max_score, 3),
            "evidence": evidence
        }
