class CognitiveSynthesis:

    def synthesize(

        self,

        reasoning,

        context,

        ensemble=None

    ):

        winner = reasoning.get(

            "winner",

            {}

        )

        runner_up = reasoning.get(

            "runner_up"

        )

        primary = winner.get(

            "winner",

            "Sem conclusao"

        )

        secondary = ""

        if runner_up:

            secondary = (

                runner_up.get(

                    "winner",

                    ""

                )

            )

        synthesis = primary

        if secondary:

            synthesis = (

                f"{primary} "

                f"Considerando tambem: "

                f"{secondary}"

            )

        weighted_view = []

        if ensemble:

            for item in ensemble:

                weighted_view.append({

                    "strategy":

                    item["strategy"],

                    "weight":

                    item["weight"]

                })

        collective_synthesis = synthesis

        if len(weighted_view) > 1:

            collective_synthesis = (

                "Sintese composta por "

                +

                ", ".join(

                    [

                        f"{x['strategy']} ({x['weight']})"

                        for x in weighted_view

                    ]

                )

            )

        return {

            "primary":

            primary,

            "secondary":

            secondary,

            "synthesis":

            synthesis,

            "ensemble_synthesis":

            collective_synthesis,

            "ensemble":

            weighted_view

        }
