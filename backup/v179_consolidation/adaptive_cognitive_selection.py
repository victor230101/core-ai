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

        if len(ranking) == 0:

            return {

                "selected":
                "anomaly_reasoning",

                "promoted":
                promoted,

                "candidates":
                []
            }

        candidates = []

        for item in ranking:

            strength_score = (
                self.strength.score(
                    item["strategy"]
                )
            )

            context_score = (
                item["average_learning"]
            )

            fusion_score = round(

                (
                    context_score * 0.50
                )

                +

                (
                    strength_score * 0.50
                )

            ,3)

            candidates.append({

                "strategy":
                item["strategy"],

                "fusion_score":
                fusion_score
            })

        candidates.sort(
            key=lambda x:
            x["fusion_score"],
            reverse=True
        )

        selected = candidates[0]["strategy"]

        return {

            "selected":
            selected,

            "promoted":
            promoted,

            "candidates":
            candidates
        }
