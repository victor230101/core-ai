from cognition.coordination.cognitive_state import CognitiveState

class StateAwareGoalManager:

    def run(self,state):

        context = state.context

        if context == "has_anomaly":

            state.goal = {

                "goal":

                "Identificar e explicar a anomalia",

                "priority":

                "alta"

            }

        elif context == "growth_pattern":

            state.goal = {

                "goal":

                "Validar e sustentar crescimento",

                "priority":

                "alta"

            }

        elif context == "decline_pattern":

            state.goal = {

                "goal":

                "Reduzir perdas e restaurar estabilidade",

                "priority":

                "alta"

            }

        return state
