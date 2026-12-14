from cognition.storage.safe_json_store import SafeJsonStore

from cognition.adaptive_intelligence.strategy_mutation_engine import (
    StrategyMutationEngine
)

from cognition.adaptive_intelligence.strategy_tournament_engine import (
    StrategyTournamentEngine
)

from cognition.adaptive_intelligence.strategy_promotion_layer import (
    StrategyPromotionLayer
)

from cognition.adaptive_intelligence.cognitive_strategy_registry import (
    CognitiveStrategyRegistry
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

        self.store = SafeJsonStore(
            "data/cognitive_evolution_memory.json"
        )

    def evolve(
        self,
        base_strategy
    ):

        mutation = self.mutation.generate(
            base_strategy,
            generation=2
        )

        parent_score = 0.75

        mutation_score = (
            mutation["confidence_weight"]
            +
            mutation["context_weight"]
            +
            mutation["ensemble_weight"]
            +
            mutation["drift_sensitivity"]
        ) / 4

        result = self.tournament.compete(

            base_strategy + "_v1",

            mutation["strategy"],

            parent_score,

            mutation_score
        )

        promotion_result = (
            self.promotion.evaluate()
        )

        memory = self.store.read()

        memory.setdefault(
            "cycles",
            []
        )

        memory["cycles"].append({

            "base_strategy":
            base_strategy,

            "mutation":
            mutation,

            "winner":
            result["winner"],

            "promotion_state":
            promotion_result
        })

        self.store.write(
            memory
        )

        return {

            "mutation":
            mutation,

            "tournament":
            result,

            "promotion":
            promotion_result
        }
