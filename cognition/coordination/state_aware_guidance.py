class StateAwareGuidance:

    def run(self,state):

        guidance = {

            "top_profile":

            state.profile_learning,

            "top_mutation":

            state.mutation_learning

        }

        state.strategic_guidance = guidance

        return state
