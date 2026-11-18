class Manacher:
    def __init__(self, input_string) -> None:
        self.input_string = input_string

    def palindromic_length(self, center, diff, string):
        if center - diff < 0 or center + diff >= len(string) or string[center - diff] != string[center + diff]:
            return 0
        return 2 + self.palindromic_length(center, diff + 1, string)

    def palindromic_string(self):
        modified_string = '|'.join(self.input_string) + '|'
        max_length = 0
        max_center = 0
        for i in range(len(modified_string)):
            length = self.palindromic_length(i, 1, modified_string)
            if length > max_length:
                max_length = length
                max_center = i
        start = (max_center - max_length) // 2
        return self.input_string[start:start + max_length]