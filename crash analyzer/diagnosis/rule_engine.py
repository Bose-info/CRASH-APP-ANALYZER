def diagnose(features):
    if features["app_crash"]:
        return "Application Crash"

    if features["hang"]:
        return "Application Hang / Deadlock"

    if features["exception"]:
        return "Unhandled Runtime Exception"

    return "Crash Event (Unclassified)"
