import win32evtlog

# Real crash-related Event IDs
CRASH_EVENT_IDS = {1000, 1001, 1002, 1026}

def collect_events(limit=15):
    server = 'localhost'
    log_type = 'Application'

    handle = win32evtlog.OpenEventLog(server, log_type)
    flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ

    events = win32evtlog.ReadEventLog(handle, flags, 0)
    results = []

    for event in events:
        event_id = event.EventID & 0xFFFF

        # Ignore non-crash events
        if event_id not in CRASH_EVENT_IDS:
            continue

        results.append({
            "source": event.SourceName,
            "event_id": event_id,
            "time": event.TimeGenerated.Format(),
            "details": " ".join(event.StringInserts) if event.StringInserts else ""
        })

        if len(results) >= limit:
            break

    return results
