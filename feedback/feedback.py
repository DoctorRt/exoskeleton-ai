class FeedbackLoop:
    def wait_and_check(self):
        return True

    def update(self, cognition_state, success):
        cognition_state["last_success"] = success
        return cognition_state
