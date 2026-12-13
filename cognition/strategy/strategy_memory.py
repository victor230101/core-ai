import json
import os

class StrategyMemory:

    def __init__(self):

        self.file = "data/strategy_memory_legacy.json"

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

    def bonus(

        self,

        strategy

    ):

        return 0

    def update(

        self,

        strategy,

        gain,

        accepted

    ):

        return
