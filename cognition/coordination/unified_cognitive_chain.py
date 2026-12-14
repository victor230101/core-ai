from cognition.reasoning.multi_reasoning import MultiReasoning

from cognition.synthesis.synthesis_layer import CognitiveSynthesis

from cognition.critic.critic_layer import CognitiveCritic

from cognition.metacognition.metacognition_layer import MetacognitionLayer

class UnifiedCognitiveChain:

    def __init__(self):

        self.reasoning = MultiReasoning()

        self.synthesis = CognitiveSynthesis()

        self.critic = CognitiveCritic()

        self.meta = MetacognitionLayer()

    def run(

        self,

        state

    ):

        hypotheses = [

            "Existe possivel anomalia.",

            "Existe tendencia de crescimento.",

            "Existe regularidade entre elementos."

        ]

        strategies = {

            "strategies":[

                {

                    "name":
                    "anomaly_reasoning",

                    "score":
                    5

                },

                {

                    "name":
                    "statistical_reasoning",

                    "score":
                    4

                },

                {

                    "name":
                    "structural_reasoning",

                    "score":
                    3

                }

            ]

        }

        reasoning = self.reasoning.evaluate(

            hypotheses,

            strategies,

            max(

                state.final_confidence,

                0.5

            )

        )

        synthesis = self.synthesis.synthesize(

            reasoning,

            state.context

        )

        critic = self.critic.evaluate(

            synthesis,

            reasoning

        )

        meta = self.meta.explain(

            reasoning["winner"],

            reasoning,

            state.context,

            state.final_confidence

        )

        state.reasoning = reasoning

        state.synthesis = synthesis

        state.critic = critic

        state.metacognition = meta

        return state
