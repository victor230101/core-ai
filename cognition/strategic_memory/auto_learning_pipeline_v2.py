from cognition.strategic_memory.auto_learning_pipeline import AutoLearningPipeline

from cognition.strategic_memory.experience_consolidator import ExperienceConsolidator

class AutoLearningPipelineV2:

    def __init__(self):

        self.learning = AutoLearningPipeline()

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

        learning = self.learning.process(

            goal,

            plan,

            alignment,

            confidence,

            profile

        )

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

        return {

            "learning":

            learning,

            "consolidation":

            consolidation

        }
