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

        elif "constante" in text:

            goal = (

                "Monitorar estado "

                "estavel"

            )

            priority = "media"

        elif "insuficiente" in text:

            goal = (

                "Coletar "

                "mais informacoes"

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
