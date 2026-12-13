import json
import os

class MetaLearning:

    def __init__(self):

        self.file = "data/metamodel.json"

        if not os.path.exists(self.file):

            with open(self.file, "w", encoding="utf-8") as f:

                json.dump([], f)

    def record(self, pattern, hypothesis, success):

        data = self.get_all()

        data.append({

            "pattern": pattern,

            "hypothesis": hypothesis,

            "success": success

        })

        with open(self.file, "w", encoding="utf-8") as f:

            json.dump(
                data,
                f,
                ensure_ascii=False,
                indent=4
            )

    def get_all(self):

        with open(self.file, "r", encoding="utf-8") as f:

            return json.load(f)
