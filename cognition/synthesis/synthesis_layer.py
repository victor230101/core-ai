class CognitiveSynthesis:

    def synthesize(

        self,

        multi_reasoning,

        context

    ):

        results = multi_reasoning.get(
            "results",
            []
        )

        if len(results) == 0:

            return {

                "synthesis":
                None

            }

        primary = results[0]

        secondary = None

        if len(results) > 1:

            secondary = results[1]

        primary_text = primary[
            "winner"
        ]

        if secondary is None:

            return {

                "primary":
                primary_text,

                "secondary":
                None,

                "synthesis":
                primary_text

            }

        secondary_text = secondary[
            "winner"
        ]

        synthesis = primary_text

        if context == "has_anomaly":

            synthesis = (

                "Existe crescimento "

                "consistente "

                "interrompido "

                "por anomalia."

            )

        elif context == "growth_pattern":

            synthesis = (

                "Existe crescimento "

                "regular "

                "entre os elementos."

            )

        elif context == "decline_pattern":

            synthesis = (

                "Existe declínio "

                "regular "

                "entre os elementos."

            )

        return {

            "primary":
            primary_text,

            "secondary":
            secondary_text,

            "synthesis":
            synthesis

        }
