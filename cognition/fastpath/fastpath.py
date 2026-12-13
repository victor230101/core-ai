class FastPathEngine:

    def evaluate(

        self,

        perception,

        pattern_data

    ):

        patterns = pattern_data.get(
            "patterns",
            []
        )

        if "insufficient_data" in patterns:

            return {

                "fastpath": True,

                "reason":
                "insufficient_data",

                "winner": {

                    "hypothesis":
                    "Dados insuficientes para inferencia.",

                    "source":
                    "fastpath",

                    "score":
                    0

                }

            }

        if "constant_sequence" in patterns:

            return {

                "fastpath": True,

                "reason":
                "constant_sequence",

                "winner": {

                    "hypothesis":
                    "Existe uma sequencia constante.",

                    "source":
                    "fastpath",

                    "score":
                    1

                }

            }

        if "unknown" in patterns:

            return {

                "fastpath": True,

                "reason":
                "unknown",

                "winner": {

                    "hypothesis":
                    "Nao foi possivel gerar hipoteses.",

                    "source":
                    "fastpath",

                    "score":
                    0

                }

            }

        return {

            "fastpath": False

        }
