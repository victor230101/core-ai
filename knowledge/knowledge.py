import json
import os

class Knowledge:

    def __init__(self):

        self.file = "data/knowledge.json"

        if not os.path.exists(self.file):

            with open(self.file, "w", encoding="utf-8") as f:

                json.dump([], f)

    def add(self, title, content):

        knowledge = self.get_all()

        knowledge.append({

            "title": title,
            "content": content

        })

        with open(self.file, "w", encoding="utf-8") as f:

            json.dump(
                knowledge,
                f,
                ensure_ascii=False,
                indent=4
            )

    def get_all(self):

        with open(self.file, "r", encoding="utf-8") as f:

            return json.load(f)
