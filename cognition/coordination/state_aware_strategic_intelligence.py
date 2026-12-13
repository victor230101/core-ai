class StateAwareStrategicIntelligence:

    def run(self,state):

        state.strategic_intelligence = {

            "learning_score":

            state.learning_metrics.get(

                "learning_score",

                0

            ),

            "confidence":

            state.final_confidence,

            "goal":

            state.goal

        }

        return state
