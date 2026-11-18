import sys

class Manacher:
    def __init__(self, input_string) -> None:
        self.input_string = input_string

    def palindromic_length(self, center, diff, string):
        if center - diff < 0 or center + diff >= len(string) or string[center - diff] != string[center + diff]:
            return 0
        return 2 + self.palindromic_length(center, diff + 1, string)

    def palindromic_string(self):
        transformed = '|'.join(self.input_string)
        n = len(transformed)
        longest_length = 0
        longest_center = 0

        for center in range(n):
            length = self.palindromic_length(center, 1, transformed)
            if length > longest_length:
                longest_length = length
                longest_center = center

        start = (longest_center - longest_length) // 2
        return self.input_string[start:start + longest_length // 2]