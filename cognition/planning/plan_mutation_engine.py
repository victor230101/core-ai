class PlanMutationEngine:

    def mutate(

        self,

        winning_plan

    ):

        tasks = winning_plan[
            "tasks"
        ]

        new_tasks = list(tasks)

        mutations = []

        if (

            "Investigar origem"

            in tasks

        ):

            new_tasks.append(

                "Validar evidencias coletadas"

            )

            mutations.append({

                "change":

                "Validar evidencias coletadas",

                "reason":

                "Aumenta confiabilidade das conclusoes.",

                "expected_gain":

                "Maior precisao"

            })

        if (

            "Medir impacto"

            in tasks

        ):

            new_tasks.append(

                "Comparar impacto historico"

            )

            mutations.append({

                "change":

                "Comparar impacto historico",

                "reason":

                "Permite verificar recorrencia.",

                "expected_gain":

                "Melhor contextualizacao"

            })

        return {

            "original_plan":

            tasks,

            "mutated_plan":

            new_tasks,

            "mutations":

            mutations

        }
