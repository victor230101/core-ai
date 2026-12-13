class ReasoningEngine:

    def evaluate(

        self,

        hypotheses,

        pattern_data,

        strategy=None

    ):

        patterns = pattern_data.get(
            "patterns",
            []
        )

        anomalies = pattern_data.get(
            "anomalies",
            []
        )

        strategy_name = "general_reasoning"

        if strategy:

            strategy_name = strategy[
                "selected"
            ]["name"]

        ranking = []

        for hypothesis in hypotheses:

            lower = hypothesis.lower()

            score = 0

            coverage = 0

            penalty = 0

            evidence = []

            defenses = []

            attacks = []

            if "crescimento" in lower:

                if "growth" in patterns:

                    score += 5

                    coverage += 1

                    evidence.append(
                        "growth"
                    )

                    defenses.append(
                        "Explica crescimento."
                    )

                if strategy_name == "statistical_reasoning":

                    score += 2

                    defenses.append(
                        "Favorecida por estrategia estatistica."
                    )

            if "queda" in lower:

                if "decline" in patterns:

                    score += 5

                    coverage += 1

                    evidence.append(
                        "decline"
                    )

                    defenses.append(
                        "Explica queda."
                    )

            if "regularidade" in lower:

                if "regular_interval" in patterns:

                    score += 5

                    coverage += 1

                    evidence.append(
                        "regular_interval"
                    )

                    defenses.append(
                        "Explica regularidade."
                    )

                if strategy_name == "structural_reasoning":

                    score += 2

                    defenses.append(
                        "Favorecida por estrategia estrutural."
                    )

            if "aritmetica" in lower:

                if "arithmetic_sequence" in patterns:

                    score += 10

                    coverage += 2

                    evidence.append(
                        "arithmetic_sequence"
                    )

                    defenses.append(
                        "Explica progressao."
                    )

            if "anomalia" in lower:

                if len(anomalies) > 0:

                    score += 8

                    coverage += 1

                    evidence.append(
                        "anomaly_detected"
                    )

                    defenses.append(
                        "Explica anomalia."
                    )

                if strategy_name == "anomaly_reasoning":

                    score += 4

                    defenses.append(
                        "Favorecida por estrategia de anomalia."
                    )

            coverage_ratio = round(

                coverage /

                max(
                    len(patterns),
                    1
                ),

                2

            )

            final_score = round(

                score *

                (
                    1 + coverage_ratio
                )

                -

                penalty,

                2

            )

            ranking.append({

                "hypothesis":
                hypothesis,

                "raw_score":
                score,

                "coverage":
                coverage_ratio,

                "penalty":
                penalty,

                "final_score":
                final_score,

                "evidence":
                evidence,

                "attacks":
                attacks,

                "defenses":
                defenses

            })

        ranking.sort(

            key=lambda x: x[
                "final_score"
            ],

            reverse=True

        )

        return {

            "winner":
            ranking[0],

            "ranking":
            ranking

        }
