class GoalFeedbackLoop:

    def evaluate(

        self,

        goal,

        simulations

    ):

        if len(simulations) == 0:

            return {

                "goal_alignment":
                0,

                "recommendation":
                "replanejar"

            }

        avg_success = round(

            sum(
                s["success"]

                for s in simulations
            )

            /

            len(simulations),

            2

        )

        avg_benefit = round(

            sum(
                s["benefit"]

                for s in simulations
            )

            /

            len(simulations),

            2

        )

        alignment = round(

            (
                avg_success

                +

                avg_benefit

            ) / 2,

            2

        )

        recommendation = "executar"

        if alignment < 0.50:

            recommendation = "replanejar"

        elif alignment < 0.70:

            recommendation = "avaliar"

        return {

            "goal":
            goal,

            "average_success":
            avg_success,

            "average_benefit":
            avg_benefit,

            "goal_alignment":
            alignment,

            "recommendation":
            recommendation

        }
