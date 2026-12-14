from cognition.coordination.adaptive_confidence import AdaptiveConfidence

class StateAwareConfidence:

    def __init__(self):

        self.adaptive = AdaptiveConfidence()

    def run(

        self,

        state

    ):

        weights = (

            state.strategy

            .get(

                "weights",

                {}

            )

            .get(

                "confidence",

                {

                    "critic": 0.25,

                    "memory": 0.25,

                    "learning": 0.25,

                    "reasoning": 0.25

                }

            )

        )

        critic_score = (

            state.critic.get(

                "critic_score",

                1.0

            )

        )

        memory_score = (

            state.strategic_intelligence

            .get(

                "memory",

                {}

            )

            .get(

                "best_confidence",

                0.80

            )

        )

        learning_score = (

            state.learning_metrics

            .get(

                "learning_score",

                0.80

            )

        )

        reasoning_score = (

            state.reasoning

            .get(

                "winner",

                {}

            )

            .get(

                "final_score",

                10

            ) / 15

        )

        state.final_confidence = (

            self.adaptive.calculate(

                critic_score,

                memory_score,

                learning_score,

                reasoning_score,

                weights

            )

        )

        return state
