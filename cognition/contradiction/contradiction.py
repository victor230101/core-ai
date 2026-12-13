class ContradictionEngine:

    def evaluate(self, winner, pattern_data):

        contradictions = []

        patterns = pattern_data["patterns"]

        anomalies = pattern_data["anomalies"]

        hypothesis = winner["hypothesis"].lower()

        if "aritmetica" in hypothesis:

            if len(anomalies) > 0:

                contradictions.append(
                    "Existem anomalias que quebram a progressao."
                )

        if "crescimento" in hypothesis:

            if "regular_interval" in patterns:

                contradictions.append(
                    "Crescimento nao explica intervalos constantes."
                )

        if "regularidade" in hypothesis:

            if "growth" in patterns:

                contradictions.append(
                    "Regularidade nao explica tendencia."
                )

        strength = "strong"

        if len(contradictions) >= 2:

            strength = "weak"

        elif len(contradictions) == 1:

            strength = "moderate"

        return {

            "contradictions": contradictions,

            "strength": strength

        }
