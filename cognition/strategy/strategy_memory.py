import json
import os

class StrategyMemory:

    def __init__(self):

        self.file = "data/strategy_memory.json"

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
                indent=4
            )

    def update(

        self,

        strategy,

        gain,

        accepted

    ):

        data = self.load()

        if strategy not in data:

            data[strategy] = {

                "wins":0,

                "losses":0,

                "total_gain":0

            }

        if accepted:

            data[strategy]["wins"] += 1

        else:

            data[strategy]["losses"] += 1

        data[strategy]["total_gain"] += gain

        self.save(data)

    def bonus(self,strategy):

        data = self.load()

        if strategy not in data:

            return 0

        wins = data[strategy]["wins"]

        losses = data[strategy]["losses"]

        gain = data[strategy]["total_gain"]

        return (

            wins

            -

            losses

            +

            gain/10

        )
