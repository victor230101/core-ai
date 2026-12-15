from cognition.storage.safe_json_store import SafeJsonStore


class EvolutionStrategyProvider:

    def __init__(self):

        self.store = SafeJsonStore(
            "data/cognitive_strategy_promotions.json"
        )

    def get_promoted(self):

        data = self.store.read()

        promoted = {}

        for item in data.get(
            "promotions",
            []
        ):

            promoted[
                item["strategy"]
            ] = {

                "win_rate":
                item.get(
                    "win_rate",
                    0
                ),

                "decision":
                item.get(
                    "decision",
                    ""
                )
            }

        return promoted
