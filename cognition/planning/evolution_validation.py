class EvolutionValidation:

    def validate(

        self,

        original,

        mutated,

        confidence

    ):

        accepted = True

        reasons = []

        if mutated["score"] < (

            original["score"] * 1.05

        ):

            accepted = False

            reasons.append(

                "Melhoria inferior a 5%."

            )

        if mutated["risk"] > original["risk"]:

            accepted = False

            reasons.append(

                "Risco aumentado."

            )

        if mutated["benefit"] < original["benefit"]:

            accepted = False

            reasons.append(

                "Beneficio reduzido."

            )

        if confidence < 0.75:

            accepted = False

            reasons.append(

                "Confianca insuficiente."

            )

        return {

            "accepted":
            accepted,

            "reasons":
            reasons,

            "original":
            original,

            "mutated":
            mutated

        }
