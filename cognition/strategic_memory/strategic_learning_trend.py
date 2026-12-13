class StrategicLearningTrend:

    def analyze(

        self,

        records

    ):

        if not records:

            return {

                "alignment_trend": 0,

                "confidence_trend": 0,

                "mutation_success_rate": 0,

                "profile_diversity": 0

            }

        alignment = round(

            sum(

                r["alignment"]

                for r in records

            ) / len(records),

            3

        )

        confidence = round(

            sum(

                r["confidence"]

                for r in records

            ) / len(records),

            3

        )

        mutation_success = round(

            sum(

                1

                for r in records

                if r.get(

                    "accepted",

                    False

                )

            )

            /

            len(records),

            3

        )

        profiles = len(

            set(

                r.get(

                    "profile",

                    "unknown"

                )

                for r in records

            )

        )

        diversity = round(

            profiles /

            max(len(records),1),

            3

        )

        return {

            "alignment_trend":
            alignment,

            "confidence_trend":
            confidence,

            "mutation_success_rate":
            mutation_success,

            "profile_diversity":
            diversity

        }
