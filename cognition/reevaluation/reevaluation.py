class ReEvaluationEngine:

    def evaluate(

        self,

        correction,

        pattern_data=None,

        original_score=0

    ):

        if pattern_data is None:

            return original_score

        patterns = pattern_data.get(
            "patterns",
            []
        )

        anomalies = pattern_data.get(
            "anomalies",
            []
        )

        score = original_score

        if len(
            correction.get(
                "missing_explanations",
                []
            )
        ) > 0:

            score += 2

        if "constant_sequence" in patterns:

            score += 1

        if len(anomalies) > 0:

            score += 1

        return round(score,2)
