class BoyerMooreSearch:
    def __init__(self, text, pattern):
        self.text, self.pattern = text, pattern
        self.textLen, self.patLen = len(text), len(pattern)

    def match_in_pattern(self, char):
        return self.pattern.rfind(char)

    def mismatch_in_text(self, currentPos):
        for i in range(self.patLen-1, -1, -1):
            if self.pattern[i] != self.text[currentPos + i]:
                return currentPos + i
        return -1

    def bad_character_heuristic(self):
        bad_char_shift = {}
        for i, char in enumerate(self.pattern):
            for j in range(self.patLen-1, i, -1):
                bad_char_shift[char] = self.patLen - j
        return [i + bad_char_shift.get(self.text[i], self.patLen) for i in range(self.textLen - self.patLen + 1) if self.text[i:i+self.patLen] == self.pattern]