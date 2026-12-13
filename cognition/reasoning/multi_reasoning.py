class MultiReasoning:

    def evaluate(

        self,

        hypotheses,

        strategies,

        confidence=0.0

    ):

        results = []

        strategy_list = []

        if isinstance(
            strategies,
            dict
        ):

            if "strategies" in strategies:

                strategy_list = strategies[
                    "strategies"
                ]

            elif "selected" in strategies:

                strategy_list = [

                    strategies[
                        "selected"
                    ]

                ]

        if len(strategy_list) == 0:

            strategy_list = [

                {

                    "name":
                    "general_reasoning",

                    "score":
                    1

                }

            ]

        top = strategy_list[:2]

        for strategy in top:

            strategy_name = strategy.get(
                "name",
                "general_reasoning"
            )

            base_score = strategy.get(
                "score",
                1
            )

            contextual_bonus = round(

                confidence * 10,

                2

            )

            final_score = round(

                base_score +

                contextual_bonus,

                2

            )

            selected = None

            if strategy_name == "anomaly_reasoning":

                for h in hypotheses:

                    if "anomalia" in h.lower():

                        selected = h
                        break

            elif strategy_name == "statistical_reasoning":

                for h in hypotheses:

                    text = h.lower()

                    if (

                        "crescimento" in text

                        or

                        "queda" in text

                        or

                        "aritmetica" in text

                    ):

                        selected = h
                        break

            elif strategy_name == "structural_reasoning":

                for h in hypotheses:

                    if (

                        "regularidade" in h.lower()

                        or

                        "constante" in h.lower()

                    ):

                        selected = h
                        break

            if selected is None and len(hypotheses) > 0:

                selected = hypotheses[0]

            results.append({

                "strategy":
                strategy_name,

                "base_score":
                base_score,

                "confidence":
                confidence,

                "final_score":
                final_score,

                "winner":
                selected

            })

        results.sort(

            key=lambda r:
            r["final_score"],

            reverse=True

        )

        return {

            "results":
            results,

            "winner":
            results[0]

        }
