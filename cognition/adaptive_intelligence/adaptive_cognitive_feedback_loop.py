from cognition.adaptive_intelligence.cognitive_strength_memory import CognitiveStrengthMemory
from cognition.adaptive_intelligence.cognitive_competitive_memory import CognitiveCompetitiveMemory

class AdaptiveCognitiveFeedbackLoop:

    def __init__(self):

        self.strength = CognitiveStrengthMemory()

        self.competitive = CognitiveCompetitiveMemory()

    def run(

        self,

        state

    ):

        learning = (

            state.learning_metrics

            .get(

                "learning_score",

                0

            )

        )

        confidence = (

            state.final_confidence

        )

        results = (

            state.reasoning

            .get(

                "results",

                []

            )

        )

        #
        # Atualizar TODAS as estratégias
        #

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

                )

                ,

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

                )

                ,

                3

            )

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

        return state
