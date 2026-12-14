class EnsembleReasoningLayer:

    def evaluate(
        self,
        reasoning,
        ensemble
    ):

        winner = reasoning.get(
            "winner",
            {}
        )

        runner_up = reasoning.get(
            "runner_up"
        )

        weighted_support = []

        consensus = 0

        ensemble_map = {}

        for item in ensemble:

            weighted_support.append({

                "strategy":
                item["strategy"],

                "weight":
                item["weight"]
            })

            ensemble_map[
                item["strategy"]
            ] = item["weight"]

            consensus += item["weight"]

        consensus = round(
            consensus,
            3
        )

        consensus_ranking = []

        for result in reasoning.get(
            "results",
            []
        ):

            strategy = result["strategy"]

            base_score = result[
                "final_score"
            ]

            support = ensemble_map.get(
                strategy,
                0
            )

            consensus_score = round(

                (
                    base_score * 0.80
                )
                +
                (
                    support * 10 * 0.20
                ),

                3
            )

            consensus_ranking.append({

                "strategy":
                strategy,

                "base_score":
                base_score,

                "ensemble_support":
                support,

                "consensus_score":
                consensus_score
            })

        consensus_ranking.sort(

            key=lambda x:
            x["consensus_score"],

            reverse=True

        )

        final_winner = winner

        promoted = False

        if len(consensus_ranking) > 0:

            top = consensus_ranking[0]

            if (

                top["strategy"]
                != winner.get(
                    "strategy"
                )

                and

                top[
                    "ensemble_support"
                ] > 0.35

            ):

                final_winner = {

                    "strategy":
                    top["strategy"],

                    "final_score":
                    top[
                        "consensus_score"
                    ]
                }

                promoted = True

        return {

            "winner":
            winner,

            "runner_up":
            runner_up,

            "ensemble":
            weighted_support,

            "consensus":
            consensus,

            "consensus_ranking":
            consensus_ranking,

            "final_winner":
            final_winner,

            "ensemble_promoted":
            promoted
        }

