class CognitiveCritic:

    def evaluate(

        self,

        synthesis_result,

        multi_reasoning=None

    ):

        primary = synthesis_result.get(
            "primary",
            ""
        )

        secondary = synthesis_result.get(
            "secondary",
            ""
        )

        synthesis = synthesis_result.get(
            "synthesis",
            ""
        )

        coverage = 0

        if primary:

            coverage += 1

        if secondary:

            coverage += 1

        coverage_ratio = round(

            coverage / 2,

            2

        )

        consistency = 1.0

        if synthesis is None:

            consistency = 0

        agreement = 0.5

        if multi_reasoning:

            strategies = len(

                multi_reasoning.get(
                    "results",
                    []
                )

            )

            if strategies >= 2:

                agreement = 1.0

        critic_score = round(

            (

                coverage_ratio

                +

                consistency

                +

                agreement

            ) / 3,

            2

        )

        return {

            "coverage":
            coverage_ratio,

            "consistency":
            consistency,

            "reasoning_agreement":
            agreement,

            "critic_score":
            critic_score

        }
