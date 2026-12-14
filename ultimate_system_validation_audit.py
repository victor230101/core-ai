import time
from collections import Counter

from brain.unified_cognitive_orchestrator import UnifiedCognitiveOrchestrator

engine = UnifiedCognitiveOrchestrator()

contexts = [

    ("has_anomaly","Identificar anomalia"),

    ("growth_pattern","Validar crescimento"),

    ("constant_sequence","Analisar estrutura"),

    ("mixed_growth_anomaly","Crescimento com anomalia"),

    ("mixed_structure_anomaly","Estrutura com anomalia"),

    ("ambiguous_case","Contexto ambíguo"),

    ("unknown","Descobrir contexto"),

    ("chaotic","Comportamento imprevisível")

]

results = {

    "errors":0,

    "executions":0

}

profiles = Counter()
strategies = Counter()

start = time.perf_counter()

for _ in range(5000):

    for context,goal in contexts:

        try:

            r = engine.run(

                context,

                goal,

                0.94

            )

            results["executions"] += 1

            strategy = (

                r.get(

                    "metadata",

                    {}

                )

                .get(

                    "cognitive_strategy",

                    "unknown"

                )

            )

            strategies[strategy] += 1

            profile = (

                r.get(

                    "profile_learning",

                    {}

                )

                .get(

                    "top",

                    {}

                )

                .get(

                    "profile",

                    "unknown"

                )

            )

            profiles[profile] += 1

        except Exception:

            results["errors"] += 1

elapsed = round(

    time.perf_counter()

    - start,

    4

)

print()

print("=" * 70)

print("ULTIMATE SYSTEM VALIDATION AUDIT")

print("=" * 70)

print()

print("executions")
print(results["executions"])

print()

print("errors")
print(results["errors"])

print()

print("throughput")
print(round(results["executions"]/elapsed,2))

print()

print("strategies")
print(dict(strategies))

print()

print("profiles")
print(dict(profiles))

print()

print("elapsed")
print(elapsed)

