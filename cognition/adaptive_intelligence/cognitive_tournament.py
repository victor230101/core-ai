from collections import defaultdict

from cognition.reasoning.multi_reasoning import MultiReasoning

class CognitiveTournament:

    def __init__(self):

        self.reasoning = MultiReasoning()

    def build_case(

        self,

        context

    ):

        cases = {

            "has_anomaly": {

                "expected":

                "anomaly_reasoning",

                "hypotheses":[

                    "Existe possivel anomalia.",

                    "Existe tendencia de crescimento.",

                    "Existe regularidade entre elementos."

                ]

            },

            "growth_pattern": {

                "expected":

                "statistical_reasoning",

                "hypotheses":[

                    "Existe tendencia de crescimento.",

                    "Existe comportamento aritmetico.",

                    "Existe regularidade simples."

                ]

            },

            "constant_sequence": {

                "expected":

                "structural_reasoning",

                "hypotheses":[

                    "Existe regularidade entre elementos.",

                    "Existe comportamento constante.",

                    "Existe estrutura repetitiva."

                ]

            },

            "mixed_growth_anomaly": {

                "expected":

                "statistical_reasoning",

                "hypotheses":[

                    "Existe tendencia de crescimento.",

                    "Existe possivel anomalia."

                ]

            },

            "mixed_structure_anomaly": {

                "expected":

                "structural_reasoning",

                "hypotheses":[

                    "Existe estrutura repetitiva.",

                    "Existe possivel anomalia."

                ]

            },

            "ambiguous_case": {

                "expected":

                "statistical_reasoning",

                "hypotheses":[

                    "Existe crescimento discreto.",

                    "Existe regularidade parcial.",

                    "Possivel anomalia pequena."

                ]

            }

        }

        return cases[context]

    def run(

        self,

        rounds=1000

    ):

        contexts = [

            "has_anomaly",

            "growth_pattern",

            "constant_sequence",

            "mixed_growth_anomaly",

            "mixed_structure_anomaly",

            "ambiguous_case"

        ]

        strategies = [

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

        leaderboard = defaultdict(

            lambda: {

                "wins":0,

                "correct":0,

                "margin_total":0,

                "quality_total":0

            }

        )

        context_board = defaultdict(

            lambda: defaultdict(int)

        )

        for _ in range(rounds):

            for context in contexts:

                case = self.build_case(

                    context

                )

                result = self.reasoning.evaluate(

                    case["hypotheses"],

                    {

                        "strategies":

                        strategies

                    },

                    0.94

                )

                winner = (

                    result["winner"]

                    ["strategy"]

                )

                expected = (

                    case["expected"]

                )

                margin = result.get(

                    "confidence_gap",

                    0

                )

                quality = (

                    1

                    if result.get(

                        "decision_quality"

                    ) == "high"

                    else

                    0.5

                    if result.get(

                        "decision_quality"

                    ) == "medium"

                    else

                    0.1

                )

                leaderboard[winner][

                    "wins"

                ] += 1

                context_board[

                    context

                ][

                    winner

                ] += 1

                leaderboard[winner][

                    "margin_total"

                ] += margin

                leaderboard[winner][

                    "quality_total"

                ] += quality

                if winner == expected:

                    leaderboard[winner][

                        "correct"

                    ] += 1

        ranking = []

        for name,data in leaderboard.items():

            wins = data["wins"]

            accuracy = round(

                data["correct"]

                /

                max(wins,1),

                3

            )

            avg_margin = round(

                data["margin_total"]

                /

                max(wins,1),

                3

            )

            avg_quality = round(

                data["quality_total"]

                /

                max(wins,1),

                3

            )

            strength_score = round(

                (

                    accuracy * 0.50

                )

                +

                (

                    avg_quality * 0.30

                )

                +

                (

                    avg_margin * 0.20

                ),

                3

            )

            ranking.append({

                "strategy":

                name,

                "wins":

                wins,

                "accuracy":

                accuracy,

                "average_margin":

                avg_margin,

                "average_quality":

                avg_quality,

                "strength_score":

                strength_score

            })

        ranking.sort(

            key=lambda x:

            x["strength_score"],

            reverse=True

        )

        return {

            "leaderboard":

            ranking,

            "contexts":

            {

                k:dict(v)

                for k,v

                in context_board.items()

            }

        }
