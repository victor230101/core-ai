class StrategyCompetition:

    def compete(
        self,
        strategies
    ):

        ranked = []

        for strategy in strategies:

            ranked.append({

                "name":
                strategy["name"],

                "base_score":
                strategy["score"],

                "memory_bonus":
                0,

                "final_score":
                strategy["score"]

            })

        ranked.sort(

            key=lambda s:

            s["final_score"],

            reverse=True

        )

        return {

            "winner":
            ranked[0],

            "ranking":
            ranked

        }
