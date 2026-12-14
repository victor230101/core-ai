class AdaptiveConfidence:

    def calculate(

        self,

        critic_score,

        memory_score,

        learning_score,

        reasoning_score,

        weights

    ):

        confidence = (

            critic_score *

            weights["critic"]

        ) + (

            memory_score *

            weights["memory"]

        ) + (

            learning_score *

            weights["learning"]

        ) + (

            reasoning_score *

            weights["reasoning"]

        )

        return round(

            min(confidence,1),

            3

        )
