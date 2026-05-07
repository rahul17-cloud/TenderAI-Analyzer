def final_decision(results):
    """
    Final eligibility decision based on
    all criteria matching results.

    Returns:
        str: "ELIGIBLE", "NOT ELIGIBLE", or "REVIEW"
    """

    if not results:
        return "REVIEW"

    has_fail = False
    has_low_confidence = False

    for result in results:

        if result["status"] == "FAIL":

            has_fail = True

            if result["confidence"] < 0.50:
                has_low_confidence = True

    if has_fail and not has_low_confidence:
        return "NOT ELIGIBLE"

    if has_fail and has_low_confidence:
        return "REVIEW"

    return "ELIGIBLE"