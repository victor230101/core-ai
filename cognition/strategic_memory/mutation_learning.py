import json
import os

class MutationLearning:

    def __init__(self):

        self.file = "data/mutation_learning.json"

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

    def update(self,mutation,gain,accepted):

        data = self.load()

        if mutation not in data:

            data[mutation] = {

                "wins": 0,
                "losses": 0,
                "total_gain": 0

            }

        if accepted:

            data[mutation]["wins"] += 1
            data[mutation]["total_gain"] += gain

        else:

            data[mutation]["losses"] += 1

        self.save(data)

    def ranking(self):

        data = self.load()

        result = []

        for name,stats in data.items():

            avg = round(

                stats["total_gain"] /

                max(stats["wins"],1),

                3

            )

            result.append({

                "mutation": name,
                "wins": stats["wins"],
                "losses": stats["losses"],
                "average_gain": avg

            })

        result.sort(
            key=lambda x: x["average_gain"],
            reverse=True
        )

        return result
