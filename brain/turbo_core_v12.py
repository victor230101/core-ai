from cognition.perception.perception import Perception
from cognition.patterns.patterns import PatternEngine
from cognition.hypothesis.hypothesis import HypothesisEngine
from cognition.strategy.strategy import StrategyEngine

from cognition.contextual_memory.contextual_memory import ContextualMemory

from cognition.analogy.analogy_engine import AnalogyEngine
from cognition.analogy.analogy_integration import AnalogyIntegration

from cognition.reasoning.multi_reasoning import MultiReasoning

from cognition.synthesis.synthesis_layer import CognitiveSynthesis
from cognition.critic.critic_layer import CognitiveCritic

from cognition.metacognition.metacognition_layer import MetacognitionLayer

from cognition.confidence.confidence_refinement import ConfidenceRefinement

from cognition.bus.cognitive_bus import CognitiveBus

class TurboCoreAIv12:

    def __init__(self):

        self.perception = Perception()
        self.patterns = PatternEngine()
        self.hypothesis = HypothesisEngine()
        self.strategy = StrategyEngine()

        self.memory = ContextualMemory()

        self.analogy = AnalogyEngine()
        self.analogy_integration = AnalogyIntegration()

        self.reasoning = MultiReasoning()

        self.synthesis = CognitiveSynthesis()
        self.critic = CognitiveCritic()

        self.meta = MetacognitionLayer()

        self.confidence_refinement = ConfidenceRefinement()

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

        strongest_strategy = strategies[
            "selected"
        ][
            "name"
        ]

        base_confidence = self.memory.confidence(

            context,

            strongest_strategy

        )

        analogy = self.analogy.compare(

            context,

            patterns

        )

        analogy_similarity = analogy[
            "similarity"
        ]

        mr = self.reasoning.evaluate(

            hypotheses,

            strategies,

            base_confidence

        )

        synthesis = self.synthesis.synthesize(

            mr,

            context

        )

        critic = self.critic.evaluate(

            synthesis

        )

        refined = self.confidence_refinement.refine(

            base_confidence,

            analogy_similarity,

            critic[
                "critic_score"
            ],

            critic[
                "consistency"
            ]

        )

        meta = self.meta.explain(

            mr["winner"],

            mr,

            context,

            refined[
                "refined_confidence"
            ]

        )

        self.bus.set(
            "context",
            context
        )

        self.bus.set(
            "patterns",
            pattern_data
        )

        self.bus.set(
            "confidence",
            refined[
                "refined_confidence"
            ]
        )

        return {

            "version":
            "V1.2.6",

            "context":
            context,

            "analogy":
            analogy,

            "confidence":
            refined,

            "winner":
            mr["winner"],

            "synthesis":
            synthesis,

            "critic":
            critic,

            "metacognition":
            meta

        }
