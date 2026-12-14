from cognition.storage.safe_json_store import SafeJsonStore
from cognition.adaptive_intelligence.cognitive_strategy_registry import (
    CognitiveStrategyRegistry
)


class StrategyTournamentEngine:

    def __init__(self):

        self.registry = (
            CognitiveStrategyRegistry()
        )

        self.store = SafeJsonStore(
            "data/cognitive_tournament_history.json"
        )

    def compete(
        self,
        strategy_a,
        strategy_b,
        score_a,
        score_b
    ):

        if score_a >= score_b:

            winner = strategy_a

            loser = strategy_b

        else:

            winner = strategy_b

            loser = strategy_a

        self.registry.win(
            winner
        )

        self.registry.loss(
            loser
        )

        history = self.store.read()

        history.setdefault(
            "matches",
            []
        )

        history["matches"].append({

            "strategy_a":
            strategy_a,

            "strategy_b":
            strategy_b,

            "score_a":
            score_a,

            "score_b":
            score_b,

            "winner":
            winner
        })

        self.store.write(
            history
        )

        return {

            "winner":
            winner,

            "loser":
            loser
        }
