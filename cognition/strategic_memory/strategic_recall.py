from cognition.strategic_memory.strategic_memory import StrategicMemory

class StrategicRecallEngine:

    def __init__(self):

        self.memory = StrategicMemory()

    def recall(

        self,

        goal

    ):

        data = self.memory.recall(
            goal
        )

        if data is None:

            return {

                "goal":
                goal,

                "found":
                False,

                "message":
                "Nenhuma experiencia encontrada."

            }

        return {

            "goal":
            goal,

            "found":
            True,

            "best_plan":
            data[
                "best_plan"
            ],

            "best_alignment":
            data[
                "best_alignment"
            ],

            "best_confidence":
            data[
                "best_confidence"
            ],

            "times_used":
            data[
                "count"
            ]

        }
