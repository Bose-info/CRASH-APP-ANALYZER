def extract_features(crash):
    source = crash["source"].lower()
    event_id = crash["event_id"]
    details = crash["details"].lower()

    return {
        "app_crash": int(event_id == 1000),
        "hang": int(event_id == 1002),
        "exception": int(event_id in (1001, 1026)),
        "memory_fault": int("0xc0000005" in details),
        "dll_fault": int("dll" in details),
        "dotnet": int(".net runtime" in source)
    }
