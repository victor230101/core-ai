import random

from cognition.storage.safe_json_store import SafeJsonStore


class StrategyMutationEngine:

    def __init__(self):

        self.store = SafeJsonStore(
            "data/cognitive_strategy_mutations.json"
        )

    def generate(
        self,
        parent_strategy,
        generation=2
    ):

        mutation = {

            "strategy":
            f"{parent_strategy}_v{generation}",

            "parent":
            parent_strategy,

            "generation":
            generation,

            "confidence_weight":
            round(
                random.uniform(
                    0.80,
                    1.20
                ),
                3
            ),

            "context_weight":
            round(
                random.uniform(
                    0.80,
                    1.20
                ),
                3
            ),

            "ensemble_weight":
            round(
                random.uniform(
                    0.80,
                    1.20
                ),
                3
            ),

            "drift_sensitivity":
            round(
                random.uniform(
                    0.80,
                    1.20
                ),
                3
            )
        }

        data = self.store.read()

        data[
            mutation["strategy"]
        ] = mutation

        self.store.write(
            data
        )

        return mutation
