class PlanRankingEngine:

    def rank(

        self,

        plans

    ):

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
                    alignment * 0.4

                    +

                    confidence * 0.4

                    +

                    min(
                        usage / 10,
                        1
                    ) * 0.2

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
