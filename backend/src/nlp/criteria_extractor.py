import re


def extract_criteria(tender_text):
    """
    Extract tender criteria from the tender text.

    Args:
        tender_text (str): The text content of the tender document

    Returns:
        list: List of criterion strings extracted from the tender
    """
    criteria = []
    lines = tender_text.split('\n')

    for line in lines:
        line = line.strip()

        if not line:
            continue

        line_lower = line.lower()

        # Skip header lines
        if any(header in line_lower for header in ['tender requirement', 'requirements:', 'tender:']):
            continue

        # Extract requirement lines
        if any(keyword in line_lower for keyword in [
            'must', 'shall', 'required', 'requirement',
            'mandatory', 'eligible', 'minimum',
            'qualification', 'experience', 'certification',
            'turnover', 'gst', 'iso',
            'deadline', 'due date', 'submission date',
            'budget', 'cost', 'price', 'amount'
        ]):
            # Clean up the line
            cleaned = re.sub(r'^\d+[\.\)]\s*', '', line).strip()
            if cleaned and len(cleaned) > 10:
                criteria.append(cleaned)

    # Remove duplicates while preserving order
    seen = set()
    unique_criteria = []
    for c in criteria:
        if c not in seen:
            seen.add(c)
            unique_criteria.append(c)

    return unique_criteria