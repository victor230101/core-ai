from cognition.strategic_memory.strategic_weight_governance import StrategicWeightGovernance

class WeightGovernedStrategy:

    def __init__(self):

        self.governance = StrategicWeightGovernance()

    def run(

        self,

        state

    ):

        learning_score = (

            state.learning_metrics.get(

                "learning_score",

                0.80

            )

        )

        profile_diversity = (

            state.profile_learning.get(

                "count",

                1

            )

        )

        mutation_success = 1.0

        top_mutation = (

            state.mutation_learning.get(

                "top",

                {}

            )

        )

        total = (

            top_mutation.get(

                "wins",

                0

            )

            +

            top_mutation.get(

                "losses",

                0

            )

        )

        if total > 0:

            mutation_success = (

                top_mutation["wins"]

                /

                total

            )

        weights = self.governance.calculate(

            learning_score,

            min(

                profile_diversity / 10,

                1

            ),

            mutation_success

        )

        state.strategy["weights"] = weights

        state.strategy["exploration_policy"] = (

            weights["exploration"]

        )

        return state
