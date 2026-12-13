from cognition.execution.execution_simulator import ExecutionSimulator

class MultiPlanGenerator:

    def __init__(self):

        self.simulator = ExecutionSimulator()

    def generate(

        self,

        goal

    ):

        conservative = [

            "Coletar evidencias",

            "Validar informacoes"

        ]

        balanced = [

            "Investigar origem",

            "Medir impacto",

            "Comparar eventos"

        ]

        aggressive = [

            "Executar mudanca imediata",

            "Projetar cenarios",

            "Aplicar mitigacao"

        ]

        return {

            "goal":
            goal,

            "plans":[

                {

                    "profile":
                    "conservative",

                    "tasks":
                    conservative

                },

                {

                    "profile":
                    "balanced",

                    "tasks":
                    balanced

                },

                {

                    "profile":
                    "aggressive",

                    "tasks":
                    aggressive

                }

            ]

        }

    def simulate(

        self,

        context,

        plans

    ):

        results = []

        for plan in plans:

            success = 0
            benefit = 0
            risk = 0

            for task in plan["tasks"]:

                sim = self.simulator.simulate(

                    context,

                    task

                )

                success += sim["success"]

                benefit += sim["benefit"]

                risk += sim["risk"]

            n = len(
                plan["tasks"]
            )

            score = round(

                (
                    success / n

                    +

                    benefit / n

                )

                -

                (
                    risk / n
                ),

                3

            )

            results.append({

                "profile":
                plan["profile"],

                "score":
                score,

                "tasks":
                plan["tasks"]

            })

        results.sort(

            key=lambda x:

            x["score"],

            reverse=True

        )

        return {

            "winner":
            results[0],

            "results":
            results

        }
