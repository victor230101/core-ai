class MetacognitionLayer:

    def explain(

        self,

        winner,

        multi_reasoning,

        context,

        confidence

    ):

        alternatives = []

        for item in multi_reasoning.get(
            "results",
            []
        ):

            if item["strategy"] != winner["strategy"]:

                alternatives.append({

                    "strategy":
                    item["strategy"],

                    "hypothesis":
                    item["winner"],

                    "score":
                    item["final_score"]

                })

        reason = (

            f"Estrategia "

            f"{winner['strategy']} "

            f"obteve melhor "

            f"pontuacao "

            f"no contexto "

            f"{context}."

        )

        why_not = []

        for alternative in alternatives:

            why_not.append(

                f"{alternative['strategy']} "

                f"teve score menor "

                f"({alternative['score']})."

            )

        return {

            "decision":

            winner["winner"],

            "winner_strategy":

            winner["strategy"],

            "confidence":

            confidence,

            "context":

            context,

            "reason":

            reason,

            "alternatives":

            alternatives,

            "why_not":

            why_not

        }
