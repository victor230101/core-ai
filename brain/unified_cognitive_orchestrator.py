from cognition.coordination.state_manager import StateManager

from cognition.coordination.unified_cognitive_chain import UnifiedCognitiveChain
from cognition.coordination.unified_strategic_chain import UnifiedStrategicChain
from cognition.coordination.unified_planning_learning_chain import UnifiedPlanningLearningChain

from cognition.coordination.state_population_layer import StatePopulationLayer
from cognition.coordination.weight_governed_strategy import WeightGovernedStrategy
from cognition.coordination.cognitive_performance_sync import CognitivePerformanceSync

from cognition.adaptive_intelligence.adaptive_cognitive_feedback_loop import AdaptiveCognitiveFeedbackLoop

from cognition.cache.cognitive_memoization import CognitiveMemoization

class UnifiedCognitiveOrchestrator:

    def __init__(self):

        self.memo = CognitiveMemoization()

        self.population = StatePopulationLayer()

        self.governed = WeightGovernedStrategy()

        self.cognitive = UnifiedCognitiveChain()

        self.strategic = UnifiedStrategicChain()

        self.planning = UnifiedPlanningLearningChain()

        self.performance = CognitivePerformanceSync()

        self.feedback = AdaptiveCognitiveFeedbackLoop()

    def run(

        self,

        context,

        goal,

        confidence=0.90

    ):

        manager = StateManager()

        manager.update(

            "context",

            context

        )

        manager.update(

            "goal",

            {

                "goal":

                goal

            }

        )

        manager.update(

            "final_confidence",

            confidence

        )

        state = manager.state

        state = self.population.run(

            state

        )

        state = self.governed.run(

            state

        )

        learning_score = (

            state.learning_metrics.get(

                "learning_score",

                0

            )

        )

        profile = (

            state.profile_learning

            .get(

                "top",

                {}

            )

            .get(

                "profile",

                ""

            )

        )

        mutation = (

            state.mutation_learning

            .get(

                "top",

                {}

            )

            .get(

                "mutation",

                ""

            )

        )

        weights = (

            state.strategy.get(

                "weights",

                {}

            )

        )

        key = self.memo.build_key(

            context,

            goal,

            weights,

            learning_score,

            profile,

            mutation

        )

        cached = self.memo.get(

            key

        )

        if cached is not None:

            cached["cache_hit"] = True

            return cached

        state = self.cognitive.run(

            state

        )

        state = self.strategic.run(

            state

        )

        state = self.planning.run(

            state

        )

        state = self.population.run(

            state

        )

        state = self.governed.run(

            state

        )

        state = self.performance.run(

            state

        )

        #
        # Adaptive Intelligence Loop
        #

        state = self.feedback.run(

            state

        )

        result = state.export()

        result["cache_hit"] = False

        self.memo.set(

            key,

            result

        )

        return result
