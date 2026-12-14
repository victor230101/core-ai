from cognition.adaptive_intelligence.cognitive_strength_memory import CognitiveStrengthMemory
from cognition.adaptive_intelligence.cognitive_competitive_memory import CognitiveCompetitiveMemory
from cognition.adaptive_intelligence.context_drift_detector import ContextDriftDetector


class AdaptiveCognitiveFeedbackLoop:

    def __init__(self):

        self.strength = CognitiveStrengthMemory()

        self.competitive = CognitiveCompetitiveMemory()

        self.drift = ContextDriftDetector()

    def run(
        self,
        state
    ):

        learning = (
            state.learning_metrics.get(
                "learning_score",
                0
            )
        )

        confidence = (
            state.final_confidence
        )

        results = (
            state.reasoning.get(
                "results",
                []
            )
        )

        drift_events = []

        for position,item in enumerate(results):

            strategy = item["strategy"]

            margin = (
                item["final_score"]
                /
                25
            )

            position_weight = {
                0:1.0,
                1:0.60,
                2:0.30
            }.get(
                position,
                0.10
            )

            strength_score = round(
                (
                    learning * 0.50
                )
                +
                (
                    confidence * 0.30
                )
                +
                (
                    margin * 0.20
                ),
                3
            )

            strength_score *= position_weight

            old_strength = (
                self.strength.score(
                    strategy
                )
            )

            blended = round(
                (
                    old_strength * 0.70
                )
                +
                (
                    strength_score * 0.30
                ),
                3
            )

            if self.drift.evaluate(
                old_strength,
                blended
            ):

                drift_events.append({

                    "strategy":
                    strategy,

                    "previous":
                    old_strength,

                    "current":
                    blended,

                    "delta":
                    self.drift.delta(
                        old_strength,
                        blended
                    )
                })

            self.strength.update(
                strategy,
                blended
            )

            self.competitive.update(
                state.context,
                strategy,
                blended
            )

        winner = results[0]

        state.metadata[
            "adaptive_strength"
        ] = (
            self.strength.score(
                winner["strategy"]
            )
        )

        state.metadata[
            "context_drift"
        ] = (
            len(drift_events) > 0
        )

        state.metadata[
            "drift_events"
        ] = drift_events

        return state
