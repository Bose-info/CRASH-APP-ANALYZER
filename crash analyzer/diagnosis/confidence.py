def confidence_score(features):
    """
    Confidence = reliability of crash detection
    based on OS-level confirmation
    """

    score = 0.60  # base confidence for confirmed crash

    if features["app_crash"]:
        score += 0.15

    if features["hang"]:
        score += 0.15

    if features["exception"]:
        score += 0.10

    if features["memory_fault"]:
        score += 0.10

    if features["dll_fault"]:
        score += 0.05

    if features["dotnet"]:
        score += 0.05

    return round(min(score, 0.95), 2)
