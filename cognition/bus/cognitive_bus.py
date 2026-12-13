class CognitiveBus:

    def __init__(self):

        self.state = {

            "input": None,

            "patterns": [],

            "context": {},

            "strategies": [],

            "reasonings": [],

            "contradictions": [],

            "winner": None,

            "confidence": 0

        }

    def set(self,key,value):

        self.state[key] = value

    def get(self,key,default=None):

        return self.state.get(
            key,
            default
        )

    def export(self):

        return self.state
