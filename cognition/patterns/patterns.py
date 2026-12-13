class PatternEngine:

    def detect(self, perception):

        result = {

            "patterns": [],

            "anomalies": [],

            "values": []

        }

        if not perception["numeric"]:

            result["patterns"].append(
                "unknown"
            )

            return result

        values = [

            float(token)

            for token in perception[
                "tokens"
            ]

        ]

        result["values"] = values

        if len(values) < 2:

            result["patterns"].append(
                "insufficient_data"
            )

            return result

        if len(set(values)) == 1:

            result["patterns"].append(
                "constant_sequence"
            )

            return result

        result["patterns"].append(
            "numeric_sequence"
        )

        growing = all(

            values[i] >

            values[i - 1]

            for i in range(
                1,
                len(values)
            )

        )

        decreasing = all(

            values[i] <

            values[i - 1]

            for i in range(
                1,
                len(values)
            )

        )

        if growing:

            result["patterns"].append(
                "growth"
            )

        if decreasing:

            result["patterns"].append(
                "decline"
            )

        differences = [

            values[i] -

            values[i - 1]

            for i in range(
                1,
                len(values)
            )

        ]

        if len(set(differences)) == 1:

            result["patterns"].append(
                "regular_interval"
            )

            result["patterns"].append(
                "arithmetic_sequence"
            )

        avg = sum(values) / len(values)

        for v in values:

            if v > avg * 1.8:

                result[
                    "anomalies"
                ].append(v)

        return result
