class CognitionLayer:
    def think(self, perception, state=None):
        if state is None:
            return {
                "goal": "demo",
                "step": 0
            }

        state["step"] += 1
        return state
