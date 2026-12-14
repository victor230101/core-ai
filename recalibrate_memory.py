import json
import time
from pathlib import Path

FILE = Path(
    "data/cognitive_strength_memory.json"
)

if not FILE.exists():

    raise SystemExit(
        "cognitive_strength_memory.json not found"
    )

with open(
    FILE,
    "r",
    encoding="utf-8"
) as f:

    data = json.load(f)

if len(data) == 0:

    raise SystemExit(
        "empty memory file"
    )

strengths = []

for item in data.values():

    strengths.append(
        item.get(
            "strength",
            1.0
        )
    )

max_strength = max(
    strengths
)

target_max = 0.60

factor = (
    target_max
    /
    max(
        max_strength,
        0.01
    )
)

for strategy in data:

    old = data[strategy][
        "strength"
    ]

    resized = round(
        old * factor,
        3
    )

    resized = max(
        resized,
        0.40
    )

    data[strategy][
        "strength"
    ] = resized

    data[strategy][
        "last_update"
    ] = time.time()

with open(
    FILE,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        data,
        f,
        indent=4,
        ensure_ascii=False
    )

print()
print("=" * 70)
print("MEMORY RECALIBRATION COMPLETE")
print("=" * 70)
print()

for k,v in data.items():

    print(
        k,
        "->",
        v["strength"]
    )
