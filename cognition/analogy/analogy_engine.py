class AnalogyEngine:

    def compare(

        self,

        context,

        patterns

    ):

        analogies = {

            "has_anomaly": {

                "analogy":
                "crescimento interrompido",

                "similarity":
                0.90

            },

            "growth_pattern": {

                "analogy":
                "crescimento regular",

                "similarity":
                0.85

            },

            "decline_pattern": {

                "analogy":
                "declinio regular",

                "similarity":
                0.85

            },

            "constant_sequence": {

                "analogy":
                "estado estavel",

                "similarity":
                0.75

            },

            "insufficient_data": {

                "analogy":
                "informacao insuficiente",

                "similarity":
                0.50

            },

            "unknown": {

                "analogy":
                "padrao desconhecido",

                "similarity":
                0.25

            }

        }

        result = analogies.get(

            context,

            {

                "analogy":
                "sem analogia",

                "similarity":
                0

            }

        )

        return {

            "context":
            context,

            "patterns":
            patterns,

            "analogy":
            result["analogy"],

            "similarity":
            result["similarity"]

        }
