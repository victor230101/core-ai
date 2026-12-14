from cognition.strategic_memory.strategic_weight_governance import StrategicWeightGovernance
from cognition.strategic_memory.adaptive_weight_recall import AdaptiveWeightRecall


class WeightGovernedStrategy:

    def __init__(self):

        self.governance = StrategicWeightGovernance()

        self.recall = AdaptiveWeightRecall()

    def _blend(
        self,
        current,
        recalled
    ):

        result = {}

        for section in current:

            result[section] = {}

            for key in current[section]:

                current_v = current[section][key]

                recalled_v = (
                    recalled
                    .get(section,{})
                    .get(key,current_v)
                )

                result[section][key] = round(

                    current_v * 0.85
                    +
                    recalled_v * 0.15

                ,4)

        return result

    def run(self,state):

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
            top_mutation.get("wins",0)
            +
            top_mutation.get("losses",0)
        )

        if total > 0:

            mutation_success = (
                top_mutation["wins"]
                /
                total
            )

        weights = self.governance.calculate(
            learning_score,
            min(profile_diversity / 10,1),
            mutation_success
        )

        recalled = self.recall.get(
            state.context
        )

        if recalled:

            weights = self._blend(
                weights,
                recalled["weights"]
            )

            state.metadata["weight_recall"] = True

        else:

            state.metadata["weight_recall"] = False

        self.recall.update(
            state.context,
            weights,
            learning_score
        )

        state.strategy["weights"] = weights

        state.strategy["exploration_policy"] = (
            weights["exploration"]
        )

        return state
