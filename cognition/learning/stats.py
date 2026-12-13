from cognition.learning.cognitive_log import CognitiveLog

class CognitiveStats:

    def generate(self):

        log = CognitiveLog()

        data = log.load()

        return {

            "analyses": len(data)

        }
