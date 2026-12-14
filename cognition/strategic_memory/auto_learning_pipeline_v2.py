from cognition.strategic_memory.experience_consolidator import ExperienceConsolidator

from cognition.strategic_memory.strategic_memory import StrategicMemory

from cognition.strategic_memory.profile_learning import StrategicProfileLearning

class AutoLearningPipelineV2:

    def __init__(self):

        self.memory = StrategicMemory()

        self.profile_learning = StrategicProfileLearning()

        self.consolidator = ExperienceConsolidator()

    def process(

        self,

        goal,

        plan,

        alignment,

        confidence,

        profile,

        similarity=0

    ):

        consolidation = self.consolidator.evaluate(

            similarity,

            alignment,

            confidence,

            alignment,

            {

                "share":

                0.5

            }

        )

        learned = False

        if consolidation["accepted"]:

            self.memory.update(

                goal,

                plan,

                alignment,

                confidence

            )

            self.profile_learning.update(

                profile,

                alignment

            )

            learned = True

        return {

            "goal":
            goal,

            "profile":
            profile,

            "alignment":
            alignment,

            "confidence":
            confidence,

            "learned":
            learned,

            "consolidation":
            consolidation

        }
