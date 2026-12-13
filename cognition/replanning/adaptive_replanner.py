class AdaptiveReplanner:

    def replan(

        self,

        goal_feedback,

        current_plan

    ):

        alignment = goal_feedback.get(

            "goal_alignment",

            0

        )

        recommendation = goal_feedback.get(

            "recommendation",

            "executar"

        )

        if alignment >= 0.70:

            return {

                "status":
                "approved",

                "plan":
                current_plan,

                "reason":
                "Plano adequado ao objetivo."

            }

        new_tasks = []

        for task in current_plan:

            if task not in new_tasks:

                new_tasks.append(task)

        if recommendation == "avaliar":

            new_tasks.insert(

                0,

                "Revisar evidencias"

            )

        if recommendation == "replanejar":

            new_tasks.insert(

                0,

                "Coletar mais informacoes"

            )

            new_tasks.insert(

                1,

                "Reavaliar contexto"

            )

        return {

            "status":
            "replanned",

            "plan":
            new_tasks,

            "reason":
            "Plano adaptado automaticamente."

        }
