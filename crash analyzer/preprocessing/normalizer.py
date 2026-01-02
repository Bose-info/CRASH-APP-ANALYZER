def normalize_log(crash):
    event_id = crash["event_id"]
    details = crash["details"].lower()

    tokens = []

    if event_id == 1000:
        tokens.append("APPLICATION_CRASH")

    if event_id == 1001:
        tokens.append("CRASH_REPORTED")

    if event_id == 1002:
        tokens.append("APPLICATION_HANG")

    if event_id == 1026:
        tokens.append("DOTNET_EXCEPTION")

    if "0xc0000005" in details:
        tokens.append("ACCESS_VIOLATION")

    if "dll" in details:
        tokens.append("DLL_FAILURE")

    if not tokens:
        tokens.append("CRASH_EVENT")

    return " ".join(tokens)
