import json
import os
from datetime import datetime

CACHE_FILE = "data/cognitive_cache.json"
BACKUP_FILE = f"data/cognitive_cache_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

def is_valid_turbo_record(record):

    if not isinstance(record, dict):
        return False

    required = [
        "version",
        "winner"
    ]

    for field in required:

        if field not in record:
            return False

    return True

if not os.path.exists(CACHE_FILE):

    with open(
        CACHE_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump({}, f)

    print("CACHE CRIADO")
    raise SystemExit()

with open(
    CACHE_FILE,
    "r",
    encoding="utf-8"
) as f:

    try:
        data = json.load(f)
    except Exception:
        data = {}

with open(
    BACKUP_FILE,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        data,
        f,
        indent=4,
        ensure_ascii=False
    )

valid_entries = {}
removed = 0

for key, value in data.items():

    if is_valid_turbo_record(value):

        valid_entries[key] = value

    else:

        removed += 1

with open(
    CACHE_FILE,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        valid_entries,
        f,
        indent=4,
        ensure_ascii=False
    )

print()
print("=" * 60)
print("COGNITIVE CACHE REPAIR")
print("=" * 60)

print()
print("BACKUP:")
print(BACKUP_FILE)

print()
print("VALID ENTRIES:")
print(len(valid_entries))

print()
print("REMOVED:")
print(removed)

print()
print("CACHE FIXED")
print()
