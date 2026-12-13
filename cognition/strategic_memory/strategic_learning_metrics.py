class StrategicLearningMetrics:

    def analyze(self,records):

        if len(records) == 0:

            return {

                "alignment_trend": 0,

                "confidence_trend": 0,

                "learning_score": 0

            }

        avg_alignment = round(

            sum(

                r["alignment"]

                for r in records

            ) / len(records),

            3

        )

        avg_confidence = round(

            sum(

                r["confidence"]

                for r in records

            ) / len(records),

            3

        )

        learning_score = round(

            (

                avg_alignment

                +

                avg_confidence

            ) / 2,

            3

        )

        return {

            "records": len(records),

            "alignment_trend": avg_alignment,

            "confidence_trend": avg_confidence,

            "learning_score": learning_score

        }
