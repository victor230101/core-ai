class StateAwareConfidence:

    def run(self,state):

        confidence = state.confidence

        learning = state.learning_metrics.get(

            "learning_score",

            0

        )

        confidence += learning * 0.10

        state.final_confidence = round(

            min(confidence,1.0),

            3

        )

        return state
