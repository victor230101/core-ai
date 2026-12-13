class GoalManager:

    def create_goal(

        self,

        conclusion,

        context

    ):

        text = conclusion.lower()

        goal = "Objetivo indefinido"

        priority = "normal"

        if "anomalia" in text:

            goal = (

                "Identificar e "

                "explicar a anomalia"

            )

            priority = "alta"

        elif "crescimento" in text:

            goal = (

                "Validar e "

                "sustentar crescimento"

            )

            priority = "alta"

        elif "queda" in text:

            goal = (

                "Reduzir perdas "

                "e restaurar estabilidade"

            )

            priority = "alta"

        elif (

            "constante" in text

            or

            "estabilidade" in text

            or

            context == "constant_sequence"

        ):

            goal = (

                "Preservar estabilidade "

                "e monitorar desvios"

            )

            priority = "media"

        elif (

            "insuficiente" in text

            or

            context == "insufficient_data"

        ):

            goal = (

                "Coletar mais informacoes"

            )

            priority = "alta"

        elif (

            context == "unknown"

            or

            text == "unknown"

        ):

            goal = (

                "Descobrir contexto "

                "e reduzir incerteza"

            )

            priority = "alta"

        return {

            "context":
            context,

            "goal":
            goal,

            "priority":
            priority,

            "source":
            conclusion

        }
