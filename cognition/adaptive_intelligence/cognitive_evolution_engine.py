from cognition.adaptive_intelligence.cognitive_strategy_registry import (
    CognitiveStrategyRegistry
)

from cognition.adaptive_intelligence.strategy_mutation_engine import (
    StrategyMutationEngine
)

from cognition.adaptive_intelligence.strategy_tournament_engine import (
    StrategyTournamentEngine
)

from cognition.adaptive_intelligence.strategy_promotion_layer import (
    StrategyPromotionLayer
)

from cognition.strategic_memory.cognitive_performance_memory import (
    CognitivePerformanceMemory
)


class CognitiveEvolutionEngine:

    def __init__(self):

        self.registry = (
            CognitiveStrategyRegistry()
        )

        self.mutation = (
            StrategyMutationEngine()
        )

        self.tournament = (
            StrategyTournamentEngine()
        )

        self.promotion = (
            StrategyPromotionLayer()
        )

        self.performance = (
            CognitivePerformanceMemory()
        )

    def _parent_score(
        self,
        strategy
    ):

        ranking = self.performance.ranking(
            "growth_pattern"
        )

        for item in ranking:

            if item["strategy"] == strategy:

                return item[
                    "average_learning"
                ]

        return 0.50

    def evolve(
        self,
        base_strategy
    ):

        mutation = self.mutation.generate(
            base_strategy,
            generation=2
        )

        parent_score = self._parent_score(
            base_strategy
        )

        mutation_score = round(

            (
                mutation["confidence_weight"]
                +
                mutation["context_weight"]
                +
                mutation["ensemble_weight"]
                +
                mutation["drift_sensitivity"]
            ) / 4

        ,4)

        result = self.tournament.compete(

            base_strategy + "_v1",

            mutation["strategy"],

            parent_score,

            mutation_score
        )

        return result
