import json
import os

class ContextualMemory:

    def __init__(self):

        self.file = "data/contextual_memory.json"

        if not os.path.exists(self.file):

            with open(
                self.file,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump({}, f)

    def load(self):

        with open(
            self.file,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    def save(self,data):

        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )

    def update(
        self,
        context,
        strategy,
        gain
    ):

        data = self.load()

        if context not in data:
            data[context] = {}

        if strategy not in data[context]:

            data[context][strategy] = {
                "count": 0,
                "total_gain": 0.0
            }

        data[context][strategy]["count"] += 1
        data[context][strategy]["total_gain"] += gain

        self.save(data)

    def expected_gain(
        self,
        context,
        strategy
    ):

        data = self.load()

        if context not in data:
            return 0.0

        if strategy not in data[context]:
            return 0.0

        entry = data[context][strategy]

        if entry["count"] == 0:
            return 0.0

        return round(
            entry["total_gain"] /
            entry["count"],
            2
        )

    def confidence(
        self,
        context,
        strategy
    ):

        gain = self.expected_gain(
            context,
            strategy
        )

        # BOOTSTRAP COGNITIVO

        bootstrap = {

            "has_anomaly": 0.50,

            "growth_pattern": 0.50,

            "decline_pattern": 0.50,

            "constant_sequence": 0.25,

            "insufficient_data": 0.25,

            "unknown": 0.10

        }

        if gain <= 0:

            return bootstrap.get(
                context,
                0.10
            )

        confidence = gain / (
            gain + 1
        )

        return round(
            confidence,
            2
        )
