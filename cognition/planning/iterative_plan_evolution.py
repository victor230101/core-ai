from cognition.planning.multi_plan_generator import MultiPlanGenerator

class IterativePlanEvolution:

    def __init__(self):

        self.generator = MultiPlanGenerator()

    def evolve(

        self,

        goal,

        context,

        max_iterations=3

    ):

        history = []

        previous_best = 0

        for iteration in range(

            max_iterations

        ):

            generated = self.generator.generate(

                goal

            )

            result = self.generator.simulate(

                context,

                generated[
                    "plans"
                ]

            )

            winner = result[
                "winner"
            ]

            score = winner[
                "score"
            ]

            history.append({

                "iteration":
                iteration + 1,

                "winner":
                winner

            })

            improvement = score - previous_best

            previous_best = score

            if improvement < 0.05:

                break

        return {

            "goal":
            goal,

            "iterations":
            len(history),

            "best_plan":
            history[-1]["winner"],

            "history":
            history

        }
