from datetime import datetime, timezone

def get_utc_timestamp():
    """
    Returns the current UTC timestamp in ISO 8601 format
    """
    return datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%SZ')

if __name__ == '__main__':
    print(get_utc_timestamp())
