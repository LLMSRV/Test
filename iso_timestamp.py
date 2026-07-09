from datetime import datetime, timezone

def get_iso_timestamp() -> str:
    """
    Return the current UTC time as an ISO‑8601 string ending with 'Z'.

    Example output: "2023-09-01T12:34:56Z"
    """
    now_utc = datetime.now(timezone.utc)
    return now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
