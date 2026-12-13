from cognition.strategic_memory.strategic_intelligence import StrategicIntelligence

from cognition.strategic_memory.auto_learning_pipeline import AutoLearningPipeline

class StrategicIntelligenceLoop:

    def __init__(self):

        self.intelligence = StrategicIntelligence()

        self.learning = AutoLearningPipeline()

    def process(

        self,

        goal,

        plan,

        alignment,

        confidence,

        profile

    ):

        state_before = self.intelligence.analyze(
            goal
        )

        learning = self.learning.process(

            goal,

            plan,

            alignment,

            confidence,

            profile

        )

        state_after = self.intelligence.analyze(
            goal
        )

        return {

            "before":
            state_before,

            "learning":
            learning,

            "after":
            state_after

        }
