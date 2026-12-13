from cognition.strategic_memory.strategic_memory import StrategicMemory
from cognition.strategic_memory.profile_learning import StrategicProfileLearning
from cognition.strategic_memory.mutation_learning import MutationLearning
from cognition.strategic_memory.strategic_learning_metrics import StrategicLearningMetrics

class StrategicIntelligence:

    def __init__(self):

        self.memory = StrategicMemory()

        self.profile_learning = StrategicProfileLearning()

        self.mutation_learning = MutationLearning()

        self.metrics = StrategicLearningMetrics()

    def analyze(self,goal):

        memory = self.memory.recall(goal)

        profiles = self.profile_learning.ranking()

        mutations = self.mutation_learning.ranking()

        records = []

        if memory:

            records.append({

                "alignment":
                memory["best_alignment"],

                "confidence":
                memory["best_confidence"]

            })

        learning = self.metrics.analyze(records)

        recommendation = "continuar"

        if learning["learning_score"] < 0.70:

            recommendation = "otimizar"

        return {

            "goal": goal,

            "memory": memory,

            "top_profile":
            profiles[0] if profiles else None,

            "top_mutation":
            mutations[0] if mutations else None,

            "learning": learning,

            "recommendation": recommendation

        }
