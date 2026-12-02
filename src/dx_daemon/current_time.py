from datetime import datetime, timezone

fmt = "%A, %B %d, %Y %I:%M:%S %p %Z"

print("--- Current Time ---")
print(f"Local time: {datetime.now().strftime(fmt)}")
print(f"UTC time:   {datetime.now(timezone.utc).strftime(fmt)}")
