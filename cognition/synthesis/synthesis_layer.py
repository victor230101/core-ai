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

                "primary": None,

                "secondary": None,

                "synthesis": None

            }

        primary = results[0]

        secondary = None

        if len(results) > 1:

            secondary = results[1]

        primary_text = primary["winner"]

        secondary_text = None

        if secondary:

            secondary_text = secondary["winner"]

        fragments = []

        if primary_text:

            fragments.append(
                primary_text
            )

        if secondary_text:

            fragments.append(
                secondary_text
            )

        synthesis = " ; ".join(
            fragments
        )

        if context == "has_anomaly":

            synthesis = (

                "Foi detectado "

                "crescimento relevante "

                "com ocorrência "

                "de anomalia."

            )

        elif context == "growth_pattern":

            synthesis = (

                "Os dados indicam "

                "crescimento consistente "

                "e regular."

            )

        elif context == "decline_pattern":

            synthesis = (

                "Os dados indicam "

                "declínio consistente "

                "e regular."

            )

        elif context == "constant_sequence":

            synthesis = (

                "Foi identificada "

                "estabilidade "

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
