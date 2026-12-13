class StrategyEngine:

    def choose(self, pattern_data):

        patterns = pattern_data.get(
            "patterns",
            []
        )

        anomalies = pattern_data.get(
            "anomalies",
            []
        )

        strategies = []

        anomaly_score = 0

        statistical_score = 0

        structural_score = 0

        if len(anomalies) > 0:

            anomaly_score += (
                len(anomalies) * 5
            )

        if "growth" in patterns:

            statistical_score += 4

        if "decline" in patterns:

            statistical_score += 4

        if "arithmetic_sequence" in patterns:

            statistical_score += 5

        if "regular_interval" in patterns:

            structural_score += 4

        strategies.append({

            "name":
            "anomaly_reasoning",

            "score":
            anomaly_score

        })

        strategies.append({

            "name":
            "statistical_reasoning",

            "score":
            statistical_score

        })

        strategies.append({

            "name":
            "structural_reasoning",

            "score":
            structural_score

        })

        strategies = [

            s for s in strategies

            if s["score"] > 0

        ]

        if len(strategies) == 0:

            strategies.append({

                "name":
                "general_reasoning",

                "score":
                1

            })

        strategies.sort(

            key=lambda x: x[
                "score"
            ],

            reverse=True

        )

        return {

            "strategies":
            strategies,

            "selected":
            strategies[0]

        }
