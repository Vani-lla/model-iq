class BoyerMooreSearch:
    def __init__(self, text, pattern):
        self.text, self.pattern = text, pattern
        self.textLen, self.patLen = len(text), len(pattern)

    def match_in_pattern(self, char):
        # Find the rightmost occurrence of a character in the pattern.
        return self.pattern.rfind(char)

    def mismatch_in_text(self, currentPos):
        # Determine the position of the first dismatch between the pattern and the text.
        for i in range(self.patLen - 1, -1, -1):
            if self.pattern[i] != self.text[currentPos + i]:
                return currentPos + i
        return -1

    def bad_character_heuristic(self):
        # Find all occurrences of the pattern in the text.
        result = []
        for i in range(self.textLen - self.patLen + 1):
            if self.mismatch_in_text(i) == -1:
                result.append(i)
        return result
