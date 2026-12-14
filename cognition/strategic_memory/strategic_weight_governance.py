class StrategicWeightGovernance:

    def calculate(

        self,

        learning_score,

        profile_diversity,

        mutation_success_rate

    ):

        weights = {

            "confidence": {

                "critic": 0.25,

                "memory": 0.25,

                "learning": 0.25,

                "reasoning": 0.25

            },

            "exploration": {

                "best_profile": 0.70,

                "second_profile": 0.20,

                "third_profile": 0.10

            },

            "ranking": {

                "alignment": 0.40,

                "confidence": 0.40,

                "usage": 0.20

            }

        }

        if profile_diversity < 0.30:

            weights["exploration"] = {

                "best_profile": 0.45,

                "second_profile": 0.30,

                "third_profile": 0.25

            }

        if learning_score > 0.95:

            weights["exploration"] = {

                "best_profile": 0.80,

                "second_profile": 0.15,

                "third_profile": 0.05

            }

        if mutation_success_rate < 0.50:

            weights["ranking"] = {

                "alignment": 0.50,

                "confidence": 0.30,

                "usage": 0.20

            }

        if (

            learning_score > 0.90

            and

            mutation_success_rate > 0.80

        ):

            weights["confidence"] = {

                "critic": 0.20,

                "memory": 0.30,

                "learning": 0.30,

                "reasoning": 0.20

            }

        return weights
