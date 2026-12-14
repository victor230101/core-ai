from cognition.storage.safe_json_store import SafeJsonStore


class CognitiveCompetitiveMemory:

    def __init__(self):

        self.store = SafeJsonStore(
            "data/cognitive_competitive_memory.json"
        )

    def load(self):

        return self.store.read()

    def save(
        self,
        data
    ):

        self.store.write(
            data
        )

    def update(
        self,
        context,
        strategy,
        strength
    ):

        data = self.load()

        if context not in data:

            data[context] = {}

        if strategy not in data[context]:

            data[context][strategy] = {

                "observations": 0,
                "strength_total": 0
            }

        item = data[context][strategy]

        item["observations"] += 1

        item["strength_total"] += strength

        self.save(
            data
        )

    def ensemble(
        self,
        context
    ):

        data = self.load()

        if context not in data:

            return []

        total_strength = 0

        candidates = []

        for name,stats in data[context].items():

            avg_strength = (

                stats["strength_total"]

                /

                max(
                    stats["observations"],
                    1
                )
            )

            total_strength += avg_strength

            candidates.append({

                "strategy":
                name,

                "strength":
                round(
                    avg_strength,
                    3
                )
            })

        for item in candidates:

            item["weight"] = round(

                item["strength"]

                /

                max(
                    total_strength,
                    1
                ),

                3
            )

        candidates.sort(

            key=lambda x:
            x["weight"],

            reverse=True
        )

        return candidates
