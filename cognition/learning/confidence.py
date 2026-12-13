from cognition.learning.metamodel import MetaLearning

class ConfidenceEngine:

    def calculate(self, pattern):

        learning = MetaLearning()

        history = learning.get_all()

        relevant = []

        for item in history:

            if item["pattern"] == pattern:

                relevant.append(item)

        if len(relevant) == 0:

            return 0.5

        successes = 0

        for item in relevant:

            if item["success"]:

                successes += 1

        return round(
            successes / len(relevant),
            2
        )
