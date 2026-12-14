import hashlib
import json
import copy
import time

class CognitiveMemoization:

    def __init__(self):

        self.cache = {}

        self.hits = 0

        self.misses = 0

    def build_key(

        self,

        context,

        goal,

        weights,

        learning_score=0,

        profile="",

        mutation=""

    ):

        payload = {

            "context":
            context,

            "goal":
            goal,

            "weights":
            weights,

            "learning_score":
            round(
                learning_score,
                3
            ),

            "profile":
            profile,

            "mutation":
            mutation

        }

        encoded = json.dumps(

            payload,

            sort_keys=True,

            ensure_ascii=False

        )

        return hashlib.sha256(

            encoded.encode()

        ).hexdigest()

    def get(

        self,

        key

    ):

        value = self.cache.get(key)

        if value is None:

            self.misses += 1

            return None

        self.hits += 1

        return copy.deepcopy(

            value["result"]

        )

    def set(

        self,

        key,

        result

    ):

        self.cache[key] = {

            "created":

            time.time(),

            "result":

            copy.deepcopy(

                result

            )

        }

    def invalidate(self):

        self.cache = {}

    def invalidate_key(

        self,

        key

    ):

        if key in self.cache:

            del self.cache[key]

    def stats(self):

        total = (

            self.hits

            +

            self.misses

        )

        hit_rate = 0

        if total > 0:

            hit_rate = round(

                self.hits /

                total,

                3

            )

        return {

            "entries":

            len(self.cache),

            "hits":

            self.hits,

            "misses":

            self.misses,

            "hit_rate":

            hit_rate

        }
