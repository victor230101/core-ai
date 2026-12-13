class StrategicExploration:

    def choose_profile(

        self,

        ranking

    ):

        if len(ranking) == 0:

            return "balanced"

        top = ranking[0]

        if top["wins"] > 10:

            if len(ranking) > 1:

                return ranking[1]["profile"]

        return top["profile"]
