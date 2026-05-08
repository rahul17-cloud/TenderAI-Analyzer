def final_decision(results):
    """
    Final eligibility decision based on percentage of passed criteria.

    Returns:
        str: "ELIGIBLE", "NOT ELIGIBLE", or "REVIEW"
    """

    if not results:
        return "REVIEW"

    total_criteria = len(results)
    passed_criteria = sum(1 for result in results if result["status"] == "PASS")
    pass_percentage = (passed_criteria / total_criteria) * 100

    print(f"Decision calculation: {passed_criteria}/{total_criteria} criteria passed ({pass_percentage:.1f}%)")

    if pass_percentage < 30:
        return "NOT ELIGIBLE"
    elif pass_percentage >= 70:
        return "ELIGIBLE"
    else:
        return "REVIEW"
