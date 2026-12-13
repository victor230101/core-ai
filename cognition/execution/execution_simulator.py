class ExecutionSimulator:

    def simulate(

        self,

        context,

        task

    ):

        success = 0.5

        risk = 0.5

        benefit = 0.5

        text = task.lower()

        if "investigar" in text:

            success = 0.90
            risk = 0.10
            benefit = 0.85

        elif "validar" in text:

            success = 0.85
            risk = 0.15
            benefit = 0.80

        elif "comparar" in text:

            success = 0.80
            risk = 0.10
            benefit = 0.75

        elif "medir" in text:

            success = 0.85
            risk = 0.10
            benefit = 0.80

        elif "projetar" in text:

            success = 0.60
            risk = 0.40
            benefit = 0.90

        recommendation = "executar"

        if risk > 0.7:

            recommendation = "reavaliar"

        return {

            "task":
            task,

            "success":
            success,

            "risk":
            risk,

            "benefit":
            benefit,

            "recommendation":
            recommendation

        }
