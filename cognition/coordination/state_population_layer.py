from cognition.coordination.strategic_runtime_cache import CACHE

from cognition.strategic_memory.profile_learning import StrategicProfileLearning
from cognition.strategic_memory.mutation_learning import MutationLearning
from cognition.strategic_memory.strategic_learning_metrics import StrategicLearningMetrics

class StatePopulationLayer:

    def __init__(self):

        self.profile_learning = StrategicProfileLearning()

        self.mutation_learning = MutationLearning()

        self.learning_metrics = StrategicLearningMetrics()

    def run(self,state):

        if CACHE.profile_ranking is None:

            CACHE.profile_ranking = (

                self.profile_learning.ranking()

            )

        if CACHE.mutation_ranking is None:

            CACHE.mutation_ranking = (

                self.mutation_learning.ranking()

            )

        profiles = CACHE.profile_ranking

        mutations = CACHE.mutation_ranking

        learning_records = []

        if state.strategic_intelligence:

            memory = state.strategic_intelligence.get(

                "memory"

            )

            if memory:

                learning_records.append({

                    "alignment":
                    memory["best_alignment"],

                    "confidence":
                    memory["best_confidence"]

                })

        state.profile_learning = {

            "top":

            profiles[0]

            if profiles else None,

            "count":

            len(profiles)

        }

        state.mutation_learning = {

            "top":

            mutations[0]

            if mutations else None,

            "count":

            len(mutations)

        }

        state.learning_metrics = (

            self.learning_metrics.analyze(

                learning_records

            )

        )

        return state
