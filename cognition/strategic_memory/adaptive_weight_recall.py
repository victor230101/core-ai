import json
import os


class AdaptiveWeightRecall:

    def __init__(self):

        self.file = "data/adaptive_weight_memory.json"

        if not os.path.exists(self.file):

            with open(
                self.file,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump(
                    {},
                    f,
                    indent=2
                )

    def _load(self):

        with open(
            self.file,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    def _save(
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
                indent=2
            )

    def get(
        self,
        context
    ):

        return self._load().get(
            context
        )

    def update(
        self,
        context,
        weights,
        score
    ):

        data = self._load()

        current = data.get(
            context
        )

        if current is None:

            data[context] = {
                "weights": weights,
                "score": score
            }

        elif score > current.get(
            "score",
            0
        ):

            data[context] = {
                "weights": weights,
                "score": score
            }

        self._save(
            data
        )
