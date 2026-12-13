class ActionPrioritizer:

    PRIORITY_RULES = {

        "has_anomaly": {

            "Investigar origem da anomalia": 30,

            "Medir impacto": 25,

            "Comparar eventos anteriores": 20,

            "Validar tendencia de crescimento": 10,

            "Projetar crescimento futuro": 5

        },

        "growth_pattern": {

            "Validar tendencia de crescimento": 30,

            "Projetar crescimento futuro": 25,

            "Monitorar continuidade": 15

        },

        "decline_pattern": {

            "Identificar causa da queda": 30,

            "Definir plano de mitigacao": 25,

            "Monitorar recuperacao": 10

        },

        "constant_sequence": {

            "Monitorar estabilidade": 25,

            "Detectar desvios futuros": 20

        },

        "insufficient_data": {

            "Coletar mais informacoes": 30,

            "Validar qualidade dos dados": 25,

            "Reclassificar contexto": 15

        },

        "unknown": {

            "Coletar informacoes": 30,

            "Buscar analogias": 25,

            "Identificar padroes": 20,

            "Reclassificar contexto": 10

        }

    }

    def prioritize(

        self,

        context,

        tasks

    ):

        scores = self.PRIORITY_RULES.get(
            context,
            {}
        )

        ranked = []

        for task in tasks:

            ranked.append({

                "task":
                task,

                "priority":
                scores.get(
                    task,
                    1
                )

            })

        ranked.sort(

            key=lambda x:

            x["priority"],

            reverse=True

        )

        return ranked
