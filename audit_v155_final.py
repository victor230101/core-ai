import json
import time

from brain.unified_cognitive_orchestrator import UnifiedCognitiveOrchestrator

engine = UnifiedCognitiveOrchestrator()

tests = [

    (

        "has_anomaly",

        "Identificar e explicar a anomalia"

    ),

    (

        "growth_pattern",

        "Validar e sustentar crescimento"

    ),

    (

        "decline_pattern",

        "Reduzir perdas e restaurar estabilidade"

    ),

    (

        "constant_sequence",

        "Preservar estabilidade e monitorar desvios"

    ),

    (

        "insufficient_data",

        "Coletar mais informacoes"

    ),

    (

        "unknown",

        "Descobrir contexto e reduzir incerteza"

    )

]

start = time.perf_counter()

executions = 0

confidence_sum = 0

learning_sum = 0

profile_hits = {}

mutation_hits = {}

for cycle in range(2000):

    for context,goal in tests:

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

                "strategic_intelligence",

                {}

            )

            .get(

                "learning",

                {}

            )

            .get(

                "learning_score",

                0

            )

        )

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

        profile_hits[profile] = (

            profile_hits.get(

                profile,

                0

            ) + 1

        )

        mutation_hits[mutation] = (

            mutation_hits.get(

                mutation,

                0

            ) + 1

        )

elapsed = round(

    time.perf_counter()

    - start,

    4

)

report = {

    "version":

    "V1.5.5",

    "executions":

    executions,

    "total_time":

    elapsed,

    "throughput":

    round(

        executions /

        elapsed,

        2

    ),

    "average_confidence":

    round(

        confidence_sum /

        executions,

        3

    ),

    "average_learning_score":

    round(

        learning_sum /

        executions,

        3

    ),

    "profile_diversity":

    len(profile_hits),

    "mutation_diversity":

    len(mutation_hits),

    "profiles":

    profile_hits,

    "mutations":

    mutation_hits

}

with open(

    "audit_v155_final.json",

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

print("V1.5.5 ULTIMATE BENCHMARK")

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

print("audit_v155_final.json")

