import time
from collections import Counter

from brain.unified_cognitive_orchestrator import UnifiedCognitiveOrchestrator

engine = UnifiedCognitiveOrchestrator()

cases = [

    ("has_anomaly","Identificar e explicar a anomalia"),

    ("growth_pattern","Validar e sustentar crescimento"),

    ("decline_pattern","Reduzir perdas e restaurar estabilidade"),

    ("constant_sequence","Preservar estabilidade"),

    ("unknown","Descobrir contexto"),

    ("insufficient_data","Coletar mais informacoes"),

    ("chaotic","Responder a comportamento imprevisivel"),

    ("risk","Mitigar risco"),

    ("hybrid","Explicar crescimento com anomalia"),

    ("exploration","Buscar oportunidades"),

    ("conflict","Resolver objetivos conflitantes"),

    ("strategic","Maximizar vantagem competitiva")

]

executions = 0

confidence_sum = 0

learning_sum = 0

quality_counter = Counter()

profiles = Counter()

mutations = Counter()

start = time.perf_counter()

for _ in range(10000):

    for context,goal in cases:

        result = engine.run(

            context,

            goal,

            0.94

        )

        executions += 1

        confidence_sum += result.get(

            "final_confidence",

            0

        )

        learning_sum += (

            result

            .get(

                "learning_metrics",

                {}

            )

            .get(

                "learning_score",

                0

            )

        )

        quality = (

            result

            .get(

                "reasoning",

                {}

            )

            .get(

                "decision_quality",

                "unknown"

            )

        )

        quality_counter[quality] += 1

        profile = (

            result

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

        mutation = (

            result

            .get(

                "mutation_learning",

                {}

            )

            .get(

                "top",

                {}

            )

            .get(

                "mutation",

                "unknown"

            )

        )

        profiles[profile] += 1

        mutations[mutation] += 1

elapsed = round(

    time.perf_counter()

    - start,

    4

)

print()

print("=" * 70)

print("ULTIMATE COGNITIVE AUDIT V2")

print("=" * 70)

print()

print("executions")
print(executions)

print()

print("throughput")
print(round(executions/elapsed,2))

print()

print("average_confidence")
print(round(confidence_sum/executions,3))

print()

print("average_learning")
print(round(learning_sum/executions,3))

print()

print("decision_quality")
print(dict(quality_counter))

print()

print("profiles")
print(dict(profiles))

print()

print("mutations")
print(dict(mutations))

print()

print("time")
print(elapsed)

