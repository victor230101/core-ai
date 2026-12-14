from cognition.adaptive_intelligence.cognitive_competitive_memory import CognitiveCompetitiveMemory
from cognition.reasoning.multi_reasoning import MultiReasoning

memory = CognitiveCompetitiveMemory()
reasoning = MultiReasoning()

contexts = [

    "has_anomaly",

    "growth_pattern",

    "constant_sequence",

    "mixed_growth_anomaly",

    "mixed_structure_anomaly",

    "ambiguous_case"

]

hypotheses_map = {

    "has_anomaly":[

        "Existe possivel anomalia.",

        "Existe tendencia de crescimento.",

        "Existe regularidade."

    ],

    "growth_pattern":[

        "Existe crescimento.",

        "Existe comportamento aritmetico.",

        "Existe estabilidade."

    ],

    "constant_sequence":[

        "Existe regularidade.",

        "Existe estrutura repetitiva.",

        "Existe constancia."

    ],

    "mixed_growth_anomaly":[

        "Existe crescimento.",

        "Existe possivel anomalia."

    ],

    "mixed_structure_anomaly":[

        "Existe estrutura repetitiva.",

        "Existe possivel anomalia."

    ],

    "ambiguous_case":[

        "Existe crescimento discreto.",

        "Existe regularidade parcial.",

        "Possivel anomalia pequena."

    ]

}

print()

print("=" * 70)

print("ENSEMBLE DECISION AUDIT")

print("=" * 70)

print()

for context in contexts:

    hypotheses = hypotheses_map[context]

    result = reasoning.evaluate(

        hypotheses,

        {

            "strategies":[

                {

                    "name":

                    "anomaly_reasoning",

                    "score":

                    5

                },

                {

                    "name":

                    "statistical_reasoning",

                    "score":

                    5

                },

                {

                    "name":

                    "structural_reasoning",

                    "score":

                    5

                }

            ]

        },

        0.94

    )

    ensemble = memory.ensemble(

        context

    )

    consensus_score = round(

        sum(

            item["weight"]

            for item in ensemble

        ),

        3

    )

    print()

    print("-" * 70)

    print(context)

    print()

    print("WINNER")

    print(

        result["winner"]["strategy"]

    )

    print()

    print("MARGIN")

    print(

        result["decision_margin"]

    )

    print()

    print("QUALITY")

    print(

        result["decision_quality"]

    )

    print()

    print("ENSEMBLE")

    print(

        ensemble

    )

    print()

    print("CONSENSUS")

    print(

        consensus_score

    )

