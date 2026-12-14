from cognition.planning.multi_plan_generator import MultiPlanGenerator

from cognition.strategic_memory.auto_learning_pipeline_v2 import AutoLearningPipelineV2

from cognition.strategic_memory.strategic_intelligence import StrategicIntelligence

class UnifiedPlanningLearningChain:

    def __init__(self):

        self.multi_plan = MultiPlanGenerator()

        self.learning = AutoLearningPipelineV2()

        self.intelligence = StrategicIntelligence()

    def run(

        self,

        state

    ):

        goal = state.goal.get(

            "goal",

            ""

        )

        context = state.context

        generated = self.multi_plan.generate(

            goal

        )

        ranking = self.multi_plan.simulate(

            context,

            generated["plans"]

        )

        winner = ranking["winner"]

        learning = self.learning.process(

            goal,

            winner["tasks"],

            0.91,

            state.final_confidence,

            winner["profile"],

            0.50

        )

        intelligence = self.intelligence.analyze(

            goal

        )

        state.plan = winner

        state.feedback = learning

        state.strategic_intelligence = intelligence

        return state
