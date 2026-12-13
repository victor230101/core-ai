import json
import os

class StrategicMemory:

    def __init__(self):

        self.file = "data/strategic_memory.json"

    def load(self):

        if not os.path.exists(self.file):

            return {}

        with open(

            self.file,

            "r",

            encoding="utf-8-sig"

        ) as f:

            return json.load(f)

    def save(self,data):

        with open(

            self.file,

            "w",

            encoding="utf-8-sig"

        ) as f:

            json.dump(

                data,

                f,

                indent=4,

                ensure_ascii=False

            )

    def update(

        self,

        goal,

        plan,

        alignment,

        confidence

    ):

        data = self.load()

        if goal not in data:

            data[goal] = {

                "count": 0,

                "best_alignment": 0,

                "best_confidence": 0,

                "best_plan": plan

            }

        data[goal]["count"] += 1

        if alignment > data[goal]["best_alignment"]:

            data[goal]["best_alignment"] = alignment

            data[goal]["best_plan"] = plan

        if confidence > data[goal]["best_confidence"]:

            data[goal]["best_confidence"] = confidence

        self.save(data)

    def recall(

        self,

        goal

    ):

        data = self.load()

        return data.get(

            goal,

            None

        )

