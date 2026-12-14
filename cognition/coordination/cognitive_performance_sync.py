from cognition.strategic_memory.cognitive_performance_memory import CognitivePerformanceMemory

class CognitivePerformanceSync:

    def __init__(self):

        self.memory = CognitivePerformanceMemory()

    def run(

        self,

        state

    ):

        winner = (

            state.reasoning

            .get(

                "winner",

                {}

            )

        )

        strategy = (

            winner.get(

                "strategy",

                "unknown"

            )

        )

        confidence = (

            state.final_confidence

        )

        learning_score = (

            state.learning_metrics

            .get(

                "learning_score",

                0

            )

        )

        self.memory.update(

            state.context,

            strategy,

            confidence,

            learning_score

        )

        state.metadata[

            "cognitive_strategy"

        ] = strategy

        return state
