class SelfCorrectionEngine:

    def improve(

        self,

        winner,

        pattern_data,

        strategy=None

    ):

        hypothesis = winner["hypothesis"]

        patterns = pattern_data.get(
            "patterns",
            []
        )

        anomalies = pattern_data.get(
            "anomalies",
            []
        )

        missing = []

        improved = hypothesis

        reason = "Nenhuma melhoria necessaria."

        if len(patterns) == 0:

            return {

                "original_hypothesis":
                hypothesis,

                "missing_explanations":
                [],

                "improved_hypothesis":
                hypothesis,

                "improvement_reason":
                reason

            }

        if "anomalia" in hypothesis.lower():

            if "growth" in patterns:

                missing.append(
                    "Nao explica o crescimento."
                )

                improved = (
                    "Existe crescimento "
                    "interrompido por "
                    "uma anomalia."
                )

                reason = (
                    "A hipotese original "
                    "nao explicava "
                    "o crescimento."
                )

        return {

            "original_hypothesis":
            hypothesis,

            "missing_explanations":
            missing,

            "improved_hypothesis":
            improved,

            "improvement_reason":
            reason

        }
