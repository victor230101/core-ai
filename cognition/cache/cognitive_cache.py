import json
import os
import hashlib

class CognitiveCache:

    def __init__(self):

        self.file = "data/cognitive_cache.json"

        if not os.path.exists(self.file):

            with open(
                self.file,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump({}, f)

    def _hash(self,input_text):

        return hashlib.md5(

            input_text.encode(
                "utf-8"
            )

        ).hexdigest()

    def load(self):

        with open(
            self.file,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    def save_all(self,data):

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

    def get(self,input_text):

        cache = self.load()

        key = self._hash(
            input_text
        )

        if key in cache:

            return {

                "cache_hit": True,

                "result":
                cache[key]

            }

        return {

            "cache_hit": False

        }

    def save(

        self,

        input_text,

        result

    ):

        cache = self.load()

        key = self._hash(
            input_text
        )

        cache[key] = result

        self.save_all(
            cache
        )
