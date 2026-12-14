import time
from collections import Counter

from brain.unified_cognitive_orchestrator import UnifiedCognitiveOrchestrator

from cognition.adaptive_intelligence.cognitive_strength_memory import CognitiveStrengthMemory

strength = CognitiveStrengthMemory()

engine = UnifiedCognitiveOrchestrator()

phases = [

    (

        "ANOMALY",

        "has_anomaly",

        "Investigar anomalia",

        2000

    ),

    (

        "GROWTH",

        "growth_pattern",

        "Validar crescimento",

        2000

    ),

    (

        "STRUCTURE",

        "constant_sequence",

        "Analisar estrutura",

        2000

    ),

    (

        "MIXED",

        "mixed_growth_anomaly",

        "Analisar crescimento e anomalia",

        2000

    ),

    (

        "AMBIGUOUS",

        "ambiguous_case",

        "Resolver contexto ambíguo",

        2000

    )

]

strategies = Counter()

drift_hits = 0

start = time.perf_counter()

for phase,context,goal,cycles in phases:

    print()
    print("=" * 70)
    print(phase)
    print("=" * 70)
    print()

    for _ in range(cycles):

        result = engine.run(

            context,

            goal,

            0.94

        )

        strategy = (

            result

            .get(

                "metadata",

                {}

            )

            .get(

                "cognitive_strategy",

                "unknown"

            )

        )

        strategies[strategy] += 1

        if (

            result

            .get(

                "metadata",

                {}

            )

            .get(

                "context_drift",

                False

            )

        ):

            drift_hits += 1

elapsed = round(

    time.perf_counter()

    - start,

    4

)

print()

print("=" * 70)

print("ULTIMATE ADAPTIVE INTELLIGENCE AUDIT")

print("=" * 70)

print()

print("THROUGHPUT")

print(

    round(

        sum(strategies.values())

        /

        elapsed,

        2

    )

)

print()

print("STRATEGY DISTRIBUTION")

print(

    dict(strategies)

)

print()

print("DRIFT DETECTIONS")

print(

    drift_hits

)

print()

print("COGNITIVE STRENGTH")

for item in strength.ranking():

    print(item)

