from cognition.strategic_memory.profile_learning import StrategicProfileLearning
from cognition.strategic_memory.mutation_learning import MutationLearning

class StrategicDashboard:

    def build(self):

        profiles = StrategicProfileLearning().ranking()

        mutations = MutationLearning().ranking()

        return {

            "top_profile":

            profiles[0]

            if profiles else None,

            "top_mutation":

            mutations[0]

            if mutations else None,

            "profile_diversity":

            len(profiles),

            "known_mutations":

            len(mutations)

        }
