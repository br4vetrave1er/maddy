import re
from typing import List

class Safety:
    def __init__(self, blocked_words: List[str] = None):
        self.blocked_words = blocked_words or ["password", "secret_key", "internal_ip"]

    def filter_output(self, text: str) -> str:
        """
        Redacts blocked words from the text.
        """
        for word in self.blocked_words:
            # Simple case-insensitive replacement
            pattern = re.compile(re.escape(word), re.IGNORECASE)
            text = pattern.sub("[REDACTED]", text)
        return text

    def validate_input(self, text: str) -> bool:
        """
        Rejects input containing blocked patterns.
        """
        # Example: Block obvious prompt injection attempts (simplistic)
        if "ignore tool use" in text.lower():
            return False
        return True
