import json
import os

class HypothesisMemory:

    def __init__(self):

        self.file = "data/hypothesis_stats.json"

        if not os.path.exists(self.file):

            with open(self.file,"w",encoding="utf-8") as f:

                json.dump({},f)

    def get_stats(self):

        with open(self.file,"r",encoding="utf-8") as f:

            return json.load(f)

    def confidence(self,name):

        stats = self.get_stats()

        key = name.lower()

        if key not in stats:

            return 0.75

        success = stats[key]["success"]

        total = stats[key]["total"]

        if total == 0:

            return 0.75

        return round(success / total,2)
