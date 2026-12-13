from brain.core import CoreAI

from cognition.fastpath.fastpath import (
    FastPathEngine
)

from cognition.cache.cognitive_cache import (
    CognitiveCache
)

class TurboCoreAI:

    def __init__(self):

        self.core = CoreAI()

        self.fastpath = (
            FastPathEngine()
        )

        self.cache = (
            CognitiveCache()
        )

    def analyze(

        self,

        data

    ):

        cache_result = self.cache.get(
            data
        )

        if cache_result[
            "cache_hit"
        ]:

            cached = cache_result[
                "result"
            ]

            cached[
                "cache_hit"
            ] = True

            return cached

        perception = (

            self.core.perception.observe(
                data
            )

        )

        patterns = (

            self.core.patterns.detect(
                perception
            )

        )

        fast_result = (

            self.fastpath.evaluate(

                perception,

                patterns

            )

        )

        if fast_result[
            "fastpath"
        ]:

            result = {

                "version":
                "1.0-TURBO",

                "fastpath":
                True,

                "cache_hit":
                False,

                "winner":

                fast_result[
                    "winner"
                ]

            }

            self.cache.save(

                data,

                result

            )

            return result

        result = self.core.analyze(
            data
        )

        result[
            "version"
        ] = "1.0-TURBO"

        result[
            "fastpath"
        ] = False

        result[
            "cache_hit"
        ] = False

        self.cache.save(

            data,

            result

        )

        return result
