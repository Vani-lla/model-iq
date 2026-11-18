class BoyerMooreSearch:
    def __init__(self, text, pattern):
        self.text, self.pattern = text, pattern
        self.textLen, self.patLen = len(text), len(pattern)

    def match_in_pattern(self, char):
        pass

    def mismatch_in_text(self, currentPos):
        pass

    def bad_character_heuristic(self):
        pass