def confidence_label(score):
    """
    Categorize confidence score.
    """

    if score >= 80:
        return "HIGH CONFIDENCE"

    elif score >= 60:
        return "MODERATE CONFIDENCE"

    else:
        return "VERIFY THIS"