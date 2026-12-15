from collections import Counter

from cognition.adaptive_intelligence.evolution_strategy_provider import (
    EvolutionStrategyProvider
)

from cognition.adaptive_intelligence.cognitive_strategy_registry import (
    CognitiveStrategyRegistry
)

from cognition.strategic_memory.cognitive_performance_memory import (
    CognitivePerformanceMemory
)

from cognition.coordination.adaptive_cognitive_selection import (
    AdaptiveCognitiveSelection
)

from brain.unified_cognitive_orchestrator import (
    UnifiedCognitiveOrchestrator
)


class PromotionQualificationSystem:

    def __init__(self):

        self.provider = (
            EvolutionStrategyProvider()
        )

        self.registry = (
            CognitiveStrategyRegistry()
        )

        self.performance = (
            CognitivePerformanceMemory()
        )

        self.selection = (
            AdaptiveCognitiveSelection()
        )

        self.engine = (
            UnifiedCognitiveOrchestrator()
        )

    def validate(self):

        promoted = (
            self.provider.get_promoted()
        )

        report = []

        contexts = [

            "growth_pattern",

            "constant_sequence",

            "mixed_growth_anomaly",

            "mixed_structure_anomaly",

            "chaotic",

            "low_information"
        ]

        for promoted_strategy in promoted:

            registry_ok = False

            performance_ok = False

            selection_hits = 0

            winner_hits = 0

            for item in self.registry.ranking():

                if item["strategy"] == promoted_strategy:

                    registry_ok = (

                        item["wins"] >= 20

                        and

                        item["win_rate"] >= 0.55
                    )

            for context in contexts:

                ranking = (
                    self.performance.ranking(
                        context
                    )
                )

                for item in ranking:

                    if item["strategy"] == promoted_strategy:

                        performance_ok = True

            for context in contexts:

                for _ in range(100):

                    selection = (
                        self.selection.select(
                            context
                        )
                    )

                    if (

                        selection["selected"]

                        ==

                        promoted_strategy

                    ):

                        selection_hits += 1

            for context in contexts:

                for _ in range(100):

                    result = self.engine.run(

                        context=context,

                        goal="promotion_validation"
                    )

                    winner = (

                        result
                        .get(
                            "reasoning",
                            {}
                        )
                        .get(
                            "winner",
                            {}
                        )
                        .get(
                            "strategy",
                            ""
                        )
                    )

                    if winner == promoted_strategy:

                        winner_hits += 1

            report.append({

                "strategy":
                promoted_strategy,

                "registry":
                registry_ok,

                "performance":
                performance_ok,

                "selection_hits":
                selection_hits,

                "winner_hits":
                winner_hits,

                "qualified":

                registry_ok

                and

                performance_ok

                and

                selection_hits > 5

                and

                winner_hits > 1
            })

        return report
