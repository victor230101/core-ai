import json
import os

class StrategicProfileLearning:

    def __init__(self):

        self.file = "data/profile_learning.json"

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

        profile,

        score

    ):

        data = self.load()

        if profile not in data:

            data[profile] = {

                "wins": 0,

                "total_score": 0

            }

        data[profile]["wins"] += 1

        data[profile]["total_score"] += score

        self.save(data)

    def ranking(self):

        data = self.load()

        results = []

        for profile,stats in data.items():

            avg = round(

                stats["total_score"]

                /

                max(

                    stats["wins"],

                    1

                ),

                3

            )

            results.append({

                "profile":
                profile,

                "wins":
                stats["wins"],

                "average_score":
                avg

            })

        results.sort(

            key=lambda x:

            x["average_score"],

            reverse=True

        )

        return results
