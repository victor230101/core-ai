class MetacognitionLayer:

    def explain(

        self,

        winner,

        reasoning,

        context,

        confidence,

        synthesis=None,

        critic=None

    ):

        runner_up = reasoning.get(

            "runner_up"

        )

        margin = reasoning.get(

            "decision_margin",

            0

        )

        confidence_gap = reasoning.get(

            "confidence_gap",

            0

        )

        quality = reasoning.get(

            "decision_quality",

            "unknown"

        )

        conflicts = []

        questions = []

        uncertainty = 0

        risk = 0

        novelty = 0

        if synthesis:

            conflicts = synthesis.get(

                "conflicts",

                []

            )

            questions = synthesis.get(

                "open_questions",

                []

            )

        if critic:

            uncertainty = critic.get(

                "uncertainty_score",

                0

            )

            risk = critic.get(

                "risk_score",

                0

            )

            novelty = critic.get(

                "novelty_score",

                0

            )

        next_information = None

        if questions:

            next_information = questions[0]

        return {

            "decision":

            winner.get(

                "winner"

            ),

            "winner_strategy":

            winner.get(

                "strategy"

            ),

            "confidence":

            confidence,

            "context":

            context,

            "decision_quality":

            quality,

            "decision_margin":

            margin,

            "confidence_gap":

            confidence_gap,

            "alternative":

            runner_up,

            "conflicts":

            conflicts,

            "unknowns":

            questions,

            "next_information":

            next_information,

            "uncertainty_score":

            uncertainty,

            "risk_score":

            risk,

            "novelty_score":

            novelty,

            "reason":

            (

                f"Estrategia "

                f"{winner.get('strategy')} "

                f"obteve melhor pontuacao "

                f"para o contexto "

                f"{context}."

            )

        }
