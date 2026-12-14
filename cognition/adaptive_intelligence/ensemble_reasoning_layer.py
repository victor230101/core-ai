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

        for item in ensemble:

            weighted_support.append({

                "strategy":

                item["strategy"],

                "weight":

                item["weight"]

            })

            consensus += item["weight"]

        consensus = round(

            consensus,

            3

        )

        return {

            "winner":

            winner,

            "runner_up":

            runner_up,

            "ensemble":

            weighted_support,

            "consensus":

            consensus

        }
