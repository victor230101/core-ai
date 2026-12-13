from cognition.coordination.cognitive_state import CognitiveState

class StateManager:

    def __init__(self):

        self.state = CognitiveState()

    def update(

        self,

        key,

        value

    ):

        setattr(

            self.state,

            key,

            value

        )

    def get(

        self,

        key,

        default=None

    ):

        return getattr(

            self.state,

            key,

            default

        )

    def export(self):

        return self.state.export()
