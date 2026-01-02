def ai_diagnose(features, normalized):
    if "APPLICATION_CRASH" in normalized and features["memory_fault"]:
        return "Critical Application Crash due to Memory Access Violation"

    if "APPLICATION_HANG" in normalized:
        return "Application Became Unresponsive (Hang Condition)"

    if "DOTNET_EXCEPTION" in normalized:
        return ".NET Runtime Unhandled Exception"

    if features["dll_fault"]:
        return "Crash due to Missing or Incompatible DLL"

    return "General Application Crash"
