class CognitiveCritic:

    def evaluate(

        self,

        synthesis,

        reasoning

    ):

        coverage = 1.0

        consistency = 1.0

        agreement = 1.0

        contradiction_score = 0.0

        uncertainty_score = 0.0

        risk_score = 0.0

        novelty_score = 0.0

        winner = reasoning.get(

            "winner",

            {}

        )

        runner_up = reasoning.get(

            "runner_up",

            {}

        )

        margin = reasoning.get(

            "decision_margin",

            0

        )

        quality = reasoning.get(

            "decision_quality",

            "medium"

        )

        if margin < 0.5:

            uncertainty_score = 0.80

        elif margin < 1.0:

            uncertainty_score = 0.50

        else:

            uncertainty_score = 0.20

        if quality == "low":

            risk_score = 0.80

        elif quality == "medium":

            risk_score = 0.40

        else:

            risk_score = 0.10

        if (

            runner_up

            and

            winner

            and

            winner.get(

                "winner"

            )

            !=

            runner_up.get(

                "winner"

            )

        ):

            contradiction_score = 0.30

        winner_text = str(

            synthesis.get(

                "primary",

                ""

            )

        ).lower()

        if (

            "anomalia" in winner_text

            or

            "incerteza" in winner_text

        ):

            novelty_score = 0.70

        else:

            novelty_score = 0.30

        critic_score = round(

            (

                coverage

                +

                consistency

                +

                agreement

            ) / 3,

            3

        )

        return {

            "coverage":
            coverage,

            "consistency":
            consistency,

            "reasoning_agreement":
            agreement,

            "critic_score":
            critic_score,

            "contradiction_score":
            contradiction_score,

            "uncertainty_score":
            uncertainty_score,

            "risk_score":
            risk_score,

            "novelty_score":
            novelty_score

        }
