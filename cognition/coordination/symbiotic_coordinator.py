class SymbioticCoordinator:

    def coordinate(

        self,

        context,

        confidence,

        analogy,

        critic,

        goal_feedback

    ):

        adjusted_confidence = confidence

        adjusted_confidence += (
            analogy.get(
                "similarity",
                0
            ) * 0.05
        )

        adjusted_confidence += (
            critic.get(
                "critic_score",
                0
            ) * 0.05
        )

        adjusted_confidence += (
            goal_feedback.get(
                "goal_alignment",
                0
            ) * 0.10
        )

        adjusted_confidence = round(

            min(
                adjusted_confidence,
                1.0
            ),

            3

        )

        recommendation = "continuar"

        if adjusted_confidence < 0.50:

            recommendation = "reavaliar"

        elif adjusted_confidence < 0.70:

            recommendation = "refinar"

        return {

            "context":
            context,

            "adjusted_confidence":
            adjusted_confidence,

            "recommendation":
            recommendation

        }
