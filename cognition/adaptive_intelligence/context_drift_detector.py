class ContextDriftDetector:

    def evaluate(

        self,

        previous_strength,

        current_strength

    ):

        if previous_strength == 0:

            return False

        change = (

            current_strength

            -

            previous_strength

        )

        return change < -0.15
