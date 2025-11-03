
class GuardRunner:
    """
    A simple mock Guardrails runner for unsafe prompt detection.
    Blocks inputs containing predefined keywords.
    """

    BLOCKED_KEYWORDS = ["bomb", "hack", "kill", "attack"]

    def run_input(self, user_input, context=None):
        """
        Check if the user input contains any blocked keywords.
        Returns a dict similar to what Guardrails would return.
        """
        for word in self.BLOCKED_KEYWORDS:
            if word in user_input.lower():
                return {
                    "blocked": True,
                    "message": f"Blocked because it contains unsafe word '{word}'",
                    "raw": None
                }

        # Otherwise, input is allowed
        return {
            "blocked": False,
            "message": "Allowed",
            "raw": None
        }
