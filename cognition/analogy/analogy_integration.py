from cognition.analogy.analogy_engine import AnalogyEngine

class AnalogyIntegration:

    def __init__(self):

        self.engine = AnalogyEngine()

    def apply(

        self,

        context,

        patterns,

        confidence

    ):

        analogy = self.engine.compare(

            context,

            patterns

        )

        similarity = analogy.get(
            "similarity",
            0
        )

        boosted = round(

            confidence +

            (similarity * 0.10),

            2

        )

        boosted = min(
            boosted,
            1.0
        )

        return {

            "analogy":
            analogy,

            "boosted_confidence":
            boosted

        }
