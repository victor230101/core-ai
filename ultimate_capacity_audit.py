import time
from collections import Counter

from brain.unified_cognitive_orchestrator import UnifiedCognitiveOrchestrator

engine = UnifiedCognitiveOrchestrator()

cases = [

    ("has_anomaly","Identificar anomalia"),

    ("growth_pattern","Validar crescimento"),

    ("constant_sequence","Analisar estrutura"),

    ("mixed_growth_anomaly","Mistura crescimento/anomalia"),

    ("mixed_structure_anomaly","Estrutura e anomalia"),

    ("ambiguous_case","Caso ambíguo"),

    ("unknown","Contexto desconhecido"),

    ("chaotic","Comportamento imprevisível"),

    ("risk","Mitigar riscos"),

    ("exploration","Buscar oportunidades"),

    ("conflict","Resolver conflito"),

    ("strategic","Maximizar vantagem"),

    ("low_information","Dados insuficientes"),

    ("high_noise","Dados contraditórios")

]

errors = 0

executions = 0

strategies = Counter()

profiles = Counter()

drifts = 0

learning_sum = 0

confidence_sum = 0

start = time.perf_counter()

for _ in range(10000):

    for context,goal in cases:

        try:

            r = engine.run(

                context,

                goal,

                0.94

            )

            executions += 1

            confidence_sum += r.get(

                "final_confidence",

                0

            )

            learning_sum += (

                r

                .get(

                    "learning_metrics",

                    {}

                )

                .get(

                    "learning_score",

                    0

                )

            )

            strategy = (

                r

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

            profile = (

                r

                .get(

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

            if (

                r

                .get(

                    "metadata",

                    {}

                )

                .get(

                    "context_drift",

                    False

                )

            ):

                drifts += 1

        except:

            errors += 1

elapsed = round(

    time.perf_counter()

    - start,

    4

)

print()

print("=" * 70)

print("ULTIMATE CAPACITY AUDIT")

print("=" * 70)

print()

print("executions")
print(executions)

print()

print("errors")
print(errors)

print()

print("throughput")
print(round(executions / elapsed,2))

print()

print("average_confidence")
print(round(confidence_sum / max(executions,1),3))

print()

print("average_learning")
print(round(learning_sum / max(executions,1),3))

print()

print("strategies")
print(dict(strategies))

print()

print("profiles")
print(dict(profiles))

print()

print("context_drifts")
print(drifts)

print()

print("elapsed")
print(elapsed)

