from cognition.storage.safe_json_store import SafeJsonStore


class CognitiveStrategyRegistry:

    def __init__(self):

        self.store = SafeJsonStore(
            "data/cognitive_strategy_registry.json"
        )

    def load(self):

        return self.store.read()

    def save(
        self,
        data
    ):

        self.store.write(
            data
        )

    def register(
        self,
        strategy,
        generation=1
    ):

        data = self.load()

        if strategy not in data:

            data[strategy] = {

                "generation":
                generation,

                "wins":
                0,

                "losses":
                0,

                "promotions":
                0
            }

            self.save(data)

    def win(
        self,
        strategy
    ):

        data = self.load()

        self.register(strategy)

        data = self.load()

        data[strategy]["wins"] += 1

        self.save(data)

    def loss(
        self,
        strategy
    ):

        data = self.load()

        self.register(strategy)

        data = self.load()

        data[strategy]["losses"] += 1

        self.save(data)

    def promote(
        self,
        strategy
    ):

        data = self.load()

        self.register(strategy)

        data = self.load()

        data[strategy]["promotions"] += 1

        self.save(data)

    def ranking(self):

        data = self.load()

        result = []

        for name,item in data.items():

            wins = item["wins"]

            losses = item["losses"]

            total = wins + losses

            rate = (
                wins / total
                if total > 0
                else 0
            )

            result.append({

                "strategy":
                name,

                "generation":
                item["generation"],

                "wins":
                wins,

                "losses":
                losses,

                "win_rate":
                round(rate,4)
            })

        result.sort(
            key=lambda x:
            x["win_rate"],
            reverse=True
        )

        return result
