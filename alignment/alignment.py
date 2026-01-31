class AlignmentLayer:
    def align(self, cognition_state):
        return {
            "action": "print",
            "step": cognition_state["step"]
        }
