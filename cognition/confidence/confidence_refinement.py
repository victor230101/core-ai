class ConfidenceRefinement:

    def refine(

        self,

        contextual_confidence,

        analogy_similarity,

        critic_score,

        reasoning_agreement

    ):

        final_confidence = round(

            (
                contextual_confidence * 0.4

                +

                analogy_similarity * 0.2

                +

                critic_score * 0.2

                +

                reasoning_agreement * 0.2

            ),

            3

        )

        return {

            "base_confidence":
            contextual_confidence,

            "analogy_similarity":
            analogy_similarity,

            "critic_score":
            critic_score,

            "reasoning_agreement":
            reasoning_agreement,

            "refined_confidence":
            final_confidence

        }
