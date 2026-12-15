from cognition.reasoning.multi_reasoning import MultiReasoning
from cognition.synthesis.synthesis_layer import CognitiveSynthesis
from cognition.critic.critic_layer import CognitiveCritic
from cognition.metacognition.metacognition_layer import MetacognitionLayer

from cognition.adaptive_intelligence.cognitive_ensemble import CognitiveEnsemble
from cognition.adaptive_intelligence.ensemble_reasoning_layer import EnsembleReasoningLayer
from cognition.adaptive_intelligence.evolution_strategy_provider import EvolutionStrategyProvider

from cognition.coordination.adaptive_cognitive_selection import (
    AdaptiveCognitiveSelection
)


class UnifiedCognitiveChain:

    def __init__(self):

        self.reasoning = MultiReasoning()

        self.synthesis = CognitiveSynthesis()

        self.critic = CognitiveCritic()

        self.meta = MetacognitionLayer()

        self.ensemble = CognitiveEnsemble()

        self.ensemble_reasoning = EnsembleReasoningLayer()

        self.evolution = EvolutionStrategyProvider()

        self.selection = AdaptiveCognitiveSelection()

    def run(
        self,
        state
    ):

        if "anomaly" in state.context:

            hypotheses = [
                "Existe possivel anomalia."
            ]

        elif "growth" in state.context:

            hypotheses = [
                "Existe tendencia de crescimento."
            ]

        elif (
            "structure" in state.context
            or
            "constant" in state.context
        ):

            hypotheses = [
                "Existe regularidade entre elementos."
            ]

        elif "ambiguous" in state.context:

            hypotheses = [
                "Existem multiplas interpretacoes possiveis."
            ]

        elif "low_information" in state.context:

            hypotheses = [
                "Existem poucos dados disponiveis."
            ]

        elif "chaotic" in state.context:

            hypotheses = [
                "Existe comportamento imprevisivel."
            ]

        else:

            hypotheses = [

                "Existe possivel anomalia.",

                "Existe tendencia de crescimento.",

                "Existe regularidade entre elementos."
            ]

        ensemble = self.ensemble.build(
            state.context
        )

        selection = self.selection.select(
            state.context
        )

        selected_strategy = (
            selection["selected"]
        )

        state.metadata[
            "selected_strategy"
        ] = selected_strategy

        strategies = []

        if len(ensemble) == 0:

            strategies = [

                {
                    "name": "anomaly_reasoning",
                    "score": 5
                },

                {
                    "name": "statistical_reasoning",
                    "score": 4
                },

                {
                    "name": "structural_reasoning",
                    "score": 3
                }
            ]

        else:

            for item in ensemble:

                drift_penalty = 0

                if item["strength"] < 0.30:

                    drift_penalty = 2

                elif item["strength"] < 0.50:

                    drift_penalty = 1

                bonus = 0

                base_name = item["strategy"]

                if (
                    selected_strategy.startswith(
                        base_name
                    )
                ):
                    bonus = 1.0

                strategies.append({

                    "name":
                    item["strategy"],

                    "score":
                    round(
                        item["weight"] * 10,
                        2
                    ),

                    "ensemble_weight":
                    item["weight"],

                    "drift_penalty":
                    drift_penalty,

                    "selection_bonus":
                    bonus
                })

        reasoning = self.reasoning.evaluate(

            hypotheses,

            {
                "strategies":
                strategies
            },

            max(
                state.final_confidence,
                0.5
            )
        )

        ensemble_reasoning = (
            self.ensemble_reasoning.evaluate(
                reasoning,
                ensemble
            )
        )

        synthesis = self.synthesis.synthesize(
            reasoning,
            state.context,
            ensemble
        )

        critic = self.critic.evaluate(
            synthesis,
            reasoning
        )

        meta = self.meta.explain(
            reasoning["winner"],
            reasoning,
            state.context,
            state.final_confidence,
            synthesis,
            critic
        )

        state.reasoning = reasoning

        state.synthesis = synthesis

        state.critic = critic

        state.metacognition = meta

        state.metadata[
            "ensemble_reasoning"
        ] = ensemble_reasoning

        state.metadata[
            "cognitive_ensemble"
        ] = ensemble

        state.metadata[
            "promoted_strategies"
        ] = self.evolution.get_promoted()

        return state
