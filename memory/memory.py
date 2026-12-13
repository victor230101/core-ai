import json
import os

class Memory:

    def __init__(self):

        self.file = "data/memory.json"

        if not os.path.exists(self.file):

            os.makedirs("data", exist_ok=True)

            with open(self.file, "w", encoding="utf-8") as f:

                json.dump([], f)

    def save(self, user_message):

        memories = self.get_all()

        memories.append(user_message)

        with open(self.file, "w", encoding="utf-8") as f:

            json.dump(memories, f, ensure_ascii=False, indent=4)

    def get_all(self):

        with open(self.file, "r", encoding="utf-8") as f:

            return json.load(f)

    def last(self):

        memories = self.get_all()

        if len(memories) == 0:

            return "Nenhuma memória"

        return memories[-1]
