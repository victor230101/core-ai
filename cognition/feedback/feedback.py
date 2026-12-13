import json
import os
from datetime import datetime

class FeedbackEngine:

    def __init__(self):

        self.file = "data/improvement_memory.json"

        if not os.path.exists(self.file):

            with open(
                self.file,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump([], f)

    def record(

        self,

        original,

        improved,

        gain,

        strategy,

        patterns

    ):

        with open(
            self.file,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        data.append({

            "original":
            original,

            "improved":
            improved,

            "gain":
            gain,

            "strategy":
            strategy,

            "patterns":
            patterns,

            "timestamp":
            datetime.now().isoformat()

        })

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

    def count(self):

        with open(
            self.file,
            "r",
            encoding="utf-8"
        ) as f:

            return len(
                json.load(f)
            )
