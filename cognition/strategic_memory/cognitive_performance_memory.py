import json
import os

class CognitivePerformanceMemory:

    def __init__(self):

        self.file = "data/cognitive_performance_memory.json"

        if not os.path.exists(self.file):

            with open(self.file,"w",encoding="utf-8") as f:

                json.dump({},f)

    def load(self):

        with open(self.file,"r",encoding="utf-8") as f:

            return json.load(f)

    def save(self,data):

        with open(self.file,"w",encoding="utf-8") as f:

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

        confidence,

        learning_score

    ):

        data = self.load()

        if context not in data:

            data[context] = {}

        if strategy not in data[context]:

            data[context][strategy] = {

                "wins":0,

                "confidence_total":0,

                "learning_total":0

            }

        item = data[context][strategy]

        item["wins"] += 1

        item["confidence_total"] += confidence

        item["learning_total"] += learning_score

        self.save(data)

    def ranking(

        self,

        context

    ):

        data = self.load()

        if context not in data:

            return []

        results = []

        for name,stats in data[context].items():

            wins = stats["wins"]

            results.append({

                "strategy":

                name,

                "wins":

                wins,

                "average_confidence":

                round(

                    stats["confidence_total"]

                    /

                    max(wins,1),

                    3

                ),

                "average_learning":

                round(

                    stats["learning_total"]

                    /

                    max(wins,1),

                    3

                )

            })

        results.sort(

            key=lambda x:

            x["average_learning"],

            reverse=True

        )

        return results
