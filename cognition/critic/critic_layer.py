class CognitiveCritic:

    def evaluate(

        self,

        synthesis_result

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

        if len(primary) > 0:

            coverage += 1

        if len(secondary) > 0:

            coverage += 1

        max_points = 2

        coverage_ratio = round(

            coverage /

            max_points,

            2

        )

        consistency = 1.0

        if synthesis is None:

            consistency = 0

        score = round(

            (
                coverage_ratio
                +
                consistency
            ) / 2,

            2

        )

        return {

            "coverage":
            coverage_ratio,

            "consistency":
            consistency,

            "critic_score":
            score

        }
