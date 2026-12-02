from datetime import datetime, timezone

print("--- Current Time ---")
print(f"Local time: {datetime.now()}")
print(f"UTC time:   {datetime.now(timezone.utc)}")
