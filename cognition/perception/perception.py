class Perception:

    def observe(self, data):

        tokens = data.split()

        numeric = True

        for item in tokens:

            try:

                float(item)

            except:

                numeric = False

                break

        return {

            "raw": data,

            "tokens": tokens,

            "count": len(tokens),

            "numeric": numeric

        }
