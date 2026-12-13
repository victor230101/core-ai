from cognition.strategic_memory.strategic_memory import StrategicMemory

class SemanticRecallEngine:

    def __init__(self):

        self.memory = StrategicMemory()

    def normalize(

        self,

        text

    ):

        return (

            text.lower()

            .replace(

                'explicar',

                'investigar'

            )

            .replace(

                'anomalia',

                'anomalo'

            )

        )

    def recall(

        self,

        goal

    ):

        data = self.memory.load()

        normalized_goal = self.normalize(

            goal

        )

        best = None

        best_score = 0

        for stored_goal in data:

            normalized_stored = self.normalize(

                stored_goal

            )

            matches = 0

            for word in normalized_goal.split():

                if word in normalized_stored:

                    matches += 1

            similarity = round(

                matches /

                max(

                    len(
                        normalized_goal.split()
                    ),

                    1

                ),

                2

            )

            if similarity > best_score:

                best_score = similarity

                best = {

                    "goal":
                    stored_goal,

                    "memory":
                    data[
                        stored_goal
                    ],

                    "similarity":
                    similarity

                }

        return best
