class PlanRankingEngine:

    def rank(

        self,

        plans,

        weights=None

    ):

        if weights is None:

            weights = {

                "alignment": 0.40,

                "confidence": 0.40,

                "usage": 0.20

            }

        ranked = []

        for plan in plans:

            alignment = plan.get(

                "best_alignment",

                0

            )

            confidence = plan.get(

                "best_confidence",

                0

            )

            usage = plan.get(

                "count",

                1

            )

            score = round(

                (

                    alignment *

                    weights[

                        "alignment"

                    ]

                )

                +

                (

                    confidence *

                    weights[

                        "confidence"

                    ]

                )

                +

                (

                    min(

                        usage / 10,

                        1

                    )

                    *

                    weights[

                        "usage"

                    ]

                ),

                3

            )

            ranked.append({

                "goal":

                plan.get(

                    "goal"

                ),

                "score":

                score,

                "plan":

                plan.get(

                    "best_plan"

                )

            })

        ranked.sort(

            key=lambda x:

            x["score"],

            reverse=True

        )

        return ranked
