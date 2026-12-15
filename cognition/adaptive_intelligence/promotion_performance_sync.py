from cognition.storage.safe_json_store import SafeJsonStore


class PromotionPerformanceSync:

    def __init__(self):

        self.promotions = SafeJsonStore(
            "data/cognitive_strategy_promotions.json"
        )

        self.performance = SafeJsonStore(
            "data/cognitive_performance_memory.json"
        )

    def sync(self):

        promoted = (
            self.promotions.read()
        )

        performance = (
            self.performance.read()
        )

        changed = False

        for item in promoted.get(
            "promotions",
            []
        ):

            strategy = item["strategy"]

            win_rate = item["win_rate"]

            for context in [

                "growth_pattern",

                "constant_sequence",

                "mixed_growth_anomaly",

                "mixed_structure_anomaly",

                "chaotic",

                "low_information"
            ]:

                if context not in performance:

                    performance[context] = {}

                if strategy not in performance[context]:

                    performance[context][strategy] = {

                        "wins": 1,

                        "confidence_total":
                        win_rate,

                        "learning_total":
                        win_rate
                    }

                    changed = True

        if changed:

            self.performance.write(
                performance
            )

        return changed
