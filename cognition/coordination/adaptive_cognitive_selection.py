from cognition.adaptive_intelligence.cognitive_strength_memory import CognitiveStrengthMemory
from cognition.strategic_memory.cognitive_performance_memory import CognitivePerformanceMemory

class AdaptiveCognitiveSelection:

    def __init__(self):

        self.performance = CognitivePerformanceMemory()

        self.strength = CognitiveStrengthMemory()

    def select(

        self,

        context

    ):

        ranking = self.performance.ranking(

            context

        )

        if len(ranking) == 0:

            return {

                "selected":

                "anomaly_reasoning",

                "candidates":

                []

            }

        candidates = []

        for item in ranking:

            strength_score = self.strength.score(

                item["strategy"]

            )

            context_score = (

                item["average_learning"]

            )

            #
            # Drift Penalty
            #

            drift_penalty = 0

            if strength_score < 0.30:

                drift_penalty = 0.40

            elif strength_score < 0.50:

                drift_penalty = 0.20

            fusion_score = round(

                (

                    context_score * 0.50

                )

                +

                (

                    strength_score * 0.50

                )

                -

                drift_penalty,

                3

            )

            candidates.append({

                "strategy":

                item["strategy"],

                "learning":

                context_score,

                "strength_score":

                strength_score,

                "drift_penalty":

                drift_penalty,

                "fusion_score":

                fusion_score

            })

        candidates.sort(

            key=lambda x:

            x["fusion_score"],

            reverse=True

        )

        return {

            "selected":

            candidates[0]["strategy"],

            "candidates":

            candidates

        }
