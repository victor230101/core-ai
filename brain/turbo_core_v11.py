from cognition.perception.perception import Perception
from cognition.patterns.patterns import PatternEngine
from cognition.hypothesis.hypothesis import HypothesisEngine
from cognition.strategy.strategy import StrategyEngine
from cognition.reasoning.multi_reasoning import MultiReasoning
from cognition.contextual_memory.contextual_memory import ContextualMemory
from cognition.bus.cognitive_bus import CognitiveBus

class TurboCoreAIv11:

    def __init__(self):

        self.perception = Perception()

        self.patterns = PatternEngine()

        self.hypothesis = HypothesisEngine()

        self.strategy = StrategyEngine()

        self.multi_reasoning = MultiReasoning()

        self.memory = ContextualMemory()

        self.bus = CognitiveBus()

    def analyze(self,input_data):

        perception = self.perception.observe(
            input_data
        )

        pattern_data = self.patterns.detect(
            perception
        )

        hypotheses = self.hypothesis.generate(
            pattern_data
        )

        strategies = self.strategy.choose(
            pattern_data
        )

        patterns = pattern_data.get(
            "patterns",
            []
        )

        anomalies = pattern_data.get(
            "anomalies",
            []
        )

        context = "general"

        if len(anomalies) > 0:

            context = "has_anomaly"

        elif "growth" in patterns:

            context = "growth_pattern"

        elif "decline" in patterns:

            context = "decline_pattern"

        elif "constant_sequence" in patterns:

            context = "constant_sequence"

        elif "insufficient_data" in patterns:

            context = "insufficient_data"

        elif "unknown" in patterns:

            context = "unknown"

        self.bus.set(
            "context",
            context
        )

        self.bus.set(
            "patterns",
            pattern_data
        )

        self.bus.set(
            "strategies",
            strategies
        )

        strongest_strategy = strategies[
            "selected"
        ][
            "name"
        ]

        confidence = self.memory.confidence(

            context,

            strongest_strategy

        )

        self.bus.set(
            "confidence",
            confidence
        )

        mr = self.multi_reasoning.evaluate(

            hypotheses,

            strategies,

            confidence

        )

        self.bus.set(
            "reasonings",
            mr
        )

        winner = mr[
            "winner"
        ]

        winner_strategy = winner[
            "strategy"
        ]

        synthetic_gain = round(

            winner[
                "final_score"
            ] / 10,

            2

        )

        self.memory.update(

            context,

            winner_strategy,

            synthetic_gain

        )

        self.bus.set(
            "winner",
            winner
        )

        return {

            "version":
            "1.1-STANDARD",

            "context":
            context,

            "confidence":
            confidence,

            "winner":
            winner,

            "multi_reasoning":
            mr,

            "bus":
            self.bus.export()

        }
