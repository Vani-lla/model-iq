class BoyerMooreSearch:
    def __init__(self, text, pattern):
        self.text, self.pattern = text, pattern
        self.textLen, self.patLen = len(text), len(pattern)

    def match_in_pattern(self, char):
        return self.pattern.rfind(char)

    def mismatch_in_text(self, currentPos):
        for i in range(self.patLen - 1, -1, -1):
            if self.text[currentPos + i] != self.pattern[i]:
                return currentPos + i
        return -1

    def bad_character_heuristic(self):
        positions = []
        i = 0
        while i <= self.textLen - self.patLen:
            mismatch = self.mismatch_in_text(i)
            if mismatch == -1:
                positions.append(i)
                i += self.patLen
            else:
                shift = max(1, mismatch - self.match_in_pattern(self.text[mismatch]))
                i += shift
        return positions