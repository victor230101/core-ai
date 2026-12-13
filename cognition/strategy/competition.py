from cognition.strategy.strategy_memory import StrategyMemory

class StrategyCompetition:

    def __init__(self):

        self.memory = StrategyMemory()

    def compete(self,strategies):

        scored = []

        for strategy in strategies:

            bonus = self.memory.bonus(

                strategy["name"]

            )

            final_score = round(

                strategy["score"]

                +

                bonus,

                2

            )

            scored.append({

                "name":
                strategy["name"],

                "base_score":
                strategy["score"],

                "memory_bonus":
                bonus,

                "final_score":
                final_score

            })

        scored.sort(

            key=lambda s:
            s["final_score"],

            reverse=True

        )

        return {

            "winner":
            scored[0],

            "ranking":
            scored

        }
