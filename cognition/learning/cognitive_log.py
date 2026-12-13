import json
import os

class CognitiveLog:

    def __init__(self):

        self.file = "data/cognitive_log.json"

        if not os.path.exists(self.file):

            with open(self.file, "w", encoding="utf-8") as f:

                json.dump([], f)

    def save(self, record):

        data = self.load()

        data.append(record)

        with open(self.file, "w", encoding="utf-8") as f:

            json.dump(
                data,
                f,
                ensure_ascii=False,
                indent=4
            )

    def load(self):

        with open(self.file, "r", encoding="utf-8") as f:

            return json.load(f)
