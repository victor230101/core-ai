from cognition.adaptive_intelligence.cognitive_competitive_memory import CognitiveCompetitiveMemory
from cognition.adaptive_intelligence.cognitive_strength_memory import CognitiveStrengthMemory

class CognitiveEnsemble:

    def __init__(self):

        self.competitive = CognitiveCompetitiveMemory()

        self.strength = CognitiveStrengthMemory()

    def build(

        self,

        context

    ):

        ensemble = self.competitive.ensemble(

            context

        )

        #
        # Fallback inteligente:
        # garante múltiplas estratégias
        #

        known = {

            item["strategy"]

            for item in ensemble

        }

        strength_ranking = (

            self.strength.ranking()

        )

        for item in strength_ranking:

            if item["strategy"] not in known:

                ensemble.append({

                    "strategy":

                    item["strategy"],

                    "strength":

                    item["strength"],

                    "weight":

                    0

                })

        #
        # recalcular pesos globais
        #

        total = sum(

            max(

                x["strength"],

                0.01

            )

            for x in ensemble

        )

        for item in ensemble:

            item["weight"] = round(

                item["strength"]

                /

                total,

                3

            )

        ensemble.sort(

            key=lambda x:

            x["weight"],

            reverse=True

        )

        return ensemble[:3]
