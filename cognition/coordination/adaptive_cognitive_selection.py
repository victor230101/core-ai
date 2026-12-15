from cognition.adaptive_intelligence.cognitive_strength_memory import CognitiveStrengthMemory
from cognition.strategic_memory.cognitive_performance_memory import CognitivePerformanceMemory
from cognition.adaptive_intelligence.evolution_strategy_provider import EvolutionStrategyProvider


class AdaptiveCognitiveSelection:

    def __init__(self):

        self.performance = CognitivePerformanceMemory()

        self.strength = CognitiveStrengthMemory()

        self.evolution = EvolutionStrategyProvider()

    def select(
        self,
        context
    ):

        ranking = self.performance.ranking(
            context
        )

        promoted = self.evolution.get_promoted()

        candidates = []

        for item in ranking:

            strategy = item["strategy"]

            strength_score = (
                self.strength.score(
                    strategy.split("_v")[0]
                )
            )

            learning_score = (
                item["average_learning"]
            )

            evolution_bonus = 0

            if strategy in promoted:

                evolution_bonus = 0.10

            fusion_score = round(

                (
                    learning_score * 0.50
                )

                +

                (
                    strength_score * 0.40
                )

                +

                evolution_bonus

            ,3)

            candidates.append({

                "strategy":
                strategy,

                "fusion_score":
                fusion_score,

                "evolution_bonus":
                evolution_bonus
            })

        candidates.sort(

            key=lambda x:
            x["fusion_score"],

            reverse=True
        )

        return {

            "selected":
            candidates[0]["strategy"],

            "candidates":
            candidates
        }
