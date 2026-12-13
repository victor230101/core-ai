import json
import time

from brain.turbo_core_v11 import TurboCoreAIv11

core = TurboCoreAIv11()

tests = [

    '2 4 6 8 100',

    '2 4 6 8 10',

    '10 8 6 4 2',

    '5 5 5 5 5',

    '100',

    'texto exemplo'

]

results = []

contexts = {}

confidence_sum = 0

start = time.perf_counter()

for cycle in range(500):

    for item in tests:

        result = core.analyze(item)

        results.append(result)

        context = result["context"]

        contexts[context] = (

            contexts.get(
                context,
                0
            ) + 1

        )

        confidence_sum += result[
            "confidence"
        ]

elapsed = round(

    time.perf_counter()

    - start,

    4

)

avg_time = round(

    elapsed

    /

    len(results),

    6

)

throughput = round(

    len(results)

    /

    elapsed,

    2

)

avg_confidence = round(

    confidence_sum

    /

    len(results),

    3

)

report = {

    "version":
    "V1.1",

    "executions":
    len(results),

    "total_time":
    elapsed,

    "average_time":
    avg_time,

    "throughput":
    throughput,

    "average_confidence":
    avg_confidence,

    "contexts":
    contexts

}

with open(

    "stress_v11_report.json",

    "w",

    encoding="utf-8"

) as f:

    json.dump(

        report,

        f,

        indent=4,

        ensure_ascii=False

    )

print()

print("=" * 70)

print("V1.1 FULL COGNITIVE STRESS TEST")

print("=" * 70)

print()

for k,v in report.items():

    print()

    print(k)

    print(v)

print()

print("=" * 70)

print("REPORT SAVED")

print("=" * 70)

print()

print("stress_v11_report.json")

