class ExperienceConsolidator:

    def evaluate(

        self,

        similarity,

        alignment,

        confidence,

        gain,

        profile_stats

    ):

        accepted = True

        reasons = []

        if similarity >= 0.99:

            accepted = False

            reasons.append(

                "Experiencia duplicada."

            )

        if gain <= 0:

            accepted = False

            reasons.append(

                "Sem ganho cognitivo."

            )

        if alignment < 0.70:

            accepted = False

            reasons.append(

                "Alignment insuficiente."

            )

        if confidence < 0.75:

            accepted = False

            reasons.append(

                "Confianca insuficiente."

            )

        profile_share = profile_stats.get(

            "share",

            0

        )

        if profile_share > 0.80:

            accepted = False

            reasons.append(

                "Perfil excessivamente dominante."

            )

        return {

            "accepted":
            accepted,

            "reasons":
            reasons

        }
