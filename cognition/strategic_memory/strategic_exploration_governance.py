import random

class StrategicExplorationGovernance:

    def choose(

        self,

        ranking,

        weights=None

    ):

        if not ranking:

            return {

                "selected":

                "balanced"

            }

        if weights is None:

            weights = {

                "best_profile": 0.70,

                "second_profile": 0.20,

                "third_profile": 0.10

            }

        roll = random.random()

        first = 0
        second = min(1,len(ranking)-1)
        third = min(2,len(ranking)-1)

        if roll < weights["best_profile"]:

            idx = first

        elif roll < (

            weights["best_profile"]

            +

            weights["second_profile"]

        ):

            idx = second

        else:

            idx = third

        return {

            "selected":

            ranking[idx]["profile"],

            "score":

            ranking[idx]["average_score"]

        }
