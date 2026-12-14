from cognition.storage.safe_json_store import SafeJsonStore
from cognition.adaptive_intelligence.cognitive_strategy_registry import (
    CognitiveStrategyRegistry
)


class StrategyPromotionLayer:

    def __init__(self):

        self.registry = (
            CognitiveStrategyRegistry()
        )

        self.store = SafeJsonStore(
            "data/cognitive_strategy_promotions.json"
        )

    def evaluate(self):

        ranking = (
            self.registry.ranking()
        )

        promotions = []

        rejections = []

        for item in ranking:

            wins = item["wins"]

            losses = item["losses"]

            total = wins + losses

            rate = item["win_rate"]

            strategy = item["strategy"]

            if total < 20:
                continue

            if rate >= 0.55:

                promotions.append({

                    "strategy":
                    strategy,

                    "win_rate":
                    rate,

                    "decision":
                    "promoted"
                })

                self.registry.promote(
                    strategy
                )

            elif rate <= 0.40:

                rejections.append({

                    "strategy":
                    strategy,

                    "win_rate":
                    rate,

                    "decision":
                    "rejected"
                })

        result = {

            "promotions":
            promotions,

            "rejections":
            rejections
        }

        self.store.write(
            result
        )

        return result
