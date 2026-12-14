import time
from concurrent.futures import ThreadPoolExecutor
from collections import Counter

from brain.unified_cognitive_orchestrator import UnifiedCognitiveOrchestrator
from cognition.adaptive_intelligence.cognitive_strength_memory import CognitiveStrengthMemory

engine = UnifiedCognitiveOrchestrator()
strength = CognitiveStrengthMemory()

strategy_counter = Counter()

def run_case(args):

    context, goal = args

    r = engine.run(

        context,

        goal,

        0.94

    )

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

    return strategy

phase1 = [

    (

        "has_anomaly",

        "Investigar anomalia"

    )

] * 5000

phase2 = [

    (

        "growth_pattern",

        "Validar crescimento"

    ),

    (

        "constant_sequence",

        "Analisar estrutura"

    )

] * 2500

phase3 = [

    (

        "mixed_growth_anomaly",

        "Contexto misto"

    ),

    (

        "mixed_structure_anomaly",

        "Contexto misto"

    ),

    (

        "ambiguous_case",

        "Contexto ambíguo"

    ),

    (

        "chaotic",

        "Contexto caótico"

    )

] * 1250

all_cases = phase1 + phase2 + phase3

start = time.perf_counter()

with ThreadPoolExecutor(max_workers=16) as pool:

    for result in pool.map(

        run_case,

        all_cases

    ):

        strategy_counter[result] += 1

elapsed = round(

    time.perf_counter()

    - start,

    4

)

print()

print("=" * 70)

print("CONTEXT DRIFT CONCURRENT STRESS TEST")

print("=" * 70)

print()

print("TOTAL CASES")

print(

    len(all_cases)

)

print()

print("THROUGHPUT")

print(

    round(

        len(all_cases)

        /

        elapsed,

        2

    )

)

print()

print("STRATEGY DISTRIBUTION")

print(

    dict(strategy_counter)

)

print()

print("COGNITIVE STRENGTH")

for item in strength.ranking():

    print(item)

