class HypothesisEngine:

    def generate(self, pattern_data):

        hypotheses = []

        patterns = pattern_data[
            "patterns"
        ]

        anomalies = pattern_data[
            "anomalies"
        ]

        if "insufficient_data" in patterns:

            return [

                "Dados insuficientes para inferencia."

            ]

        if "constant_sequence" in patterns:

            return [

                "Existe uma sequencia constante."

            ]

        if "growth" in patterns:

            hypotheses.append(

                "Existe tendencia de crescimento."

            )

        if "decline" in patterns:

            hypotheses.append(

                "Existe tendencia de queda."

            )

        if "regular_interval" in patterns:

            hypotheses.append(

                "Existe regularidade entre elementos."

            )

        if "arithmetic_sequence" in patterns:

            hypotheses.append(

                "Pode existir uma progressao aritmetica."

            )

        if len(anomalies) > 0:

            hypotheses.append(

                "Existe possivel anomalia nos dados."

            )

        if len(hypotheses) == 0:

            hypotheses.append(

                "Nao foi possivel gerar hipoteses."

            )

        return hypotheses
