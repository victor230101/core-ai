import json
import os
import time

class CognitiveStrengthMemory:

    def __init__(self):

        self.file = "data/cognitive_strength_memory.json"

        if not os.path.exists(self.file):

            with open(

                self.file,

                "w",

                encoding="utf-8"

            ) as f:

                json.dump({},f)

    def load(self):

        with open(

            self.file,

            "r",

            encoding="utf-8"

        ) as f:

            return json.load(f)

    def save(

        self,

        data

    ):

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

        strategy,

        strength

    ):

        data = self.load()

        data[strategy] = {

            "strength":

            round(

                strength,

                3

            ),

            "last_update":

            time.time()

        }

        self.save(data)

    def score(

        self,

        strategy

    ):

        data = self.load()

        if strategy not in data:

            return 1.0

        item = data[strategy]

        strength = item.get(

            "strength",

            1.0

        )

        last_update = item.get(

            "last_update",

            time.time()

        )

        age_days = (

            time.time()

            - last_update

        ) / 86400

        decay = min(

            age_days * 0.005,

            0.35

        )

        decayed_strength = round(

            max(

                strength * (1 - decay),

                0.10

            ),

            3

        )

        return decayed_strength

    def ranking(self):

        data = self.load()

        result = []

        for strategy in data:

            result.append({

                "strategy":

                strategy,

                "strength":

                self.score(

                    strategy

                )

            })

        result.sort(

            key=lambda x:

            x["strength"],

            reverse=True

        )

        return result
