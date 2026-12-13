class CognitivePlanner:

    def create_plan(

        self,

        conclusion,

        context

    ):

        tasks = []

        text = conclusion.lower()

        if "anomalia" in text:

            tasks.append(

                "Investigar origem da anomalia"

            )

            tasks.append(

                "Comparar eventos anteriores"

            )

            tasks.append(

                "Medir impacto"

            )

        if "crescimento" in text:

            tasks.append(

                "Validar tendencia de crescimento"

            )

            tasks.append(

                "Projetar crescimento futuro"

            )

        if "queda" in text:

            tasks.append(

                "Identificar causa da queda"

            )

            tasks.append(

                "Definir plano de mitigacao"

            )

        if "constante" in text:

            tasks.append(

                "Monitorar estabilidade"

            )

        if len(tasks) == 0:

            tasks.append(

                "Coletar mais informacoes"

            )

        return {

            "context":
            context,

            "conclusion":
            conclusion,

            "tasks":
            tasks

        }
