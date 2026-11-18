class Manacher:
    def __init__(self, input_string) -> None:
        self.input_string = input_string

    def palindromic_length(self, center, diff, string):
        if diff == 0:
            return 1
        left = center - diff
        right = center + diff
        if left < 0 or right >= len(string):
            return 1
        if string[left] != string[right]:
            return 1
        return 2 + self.palindromic_length(center, diff - 1, string)

    def palindromic_string(self):
        max_length = 0
        center = 0
        for i in range(len(self.input_string) * 2):
            diff = self.palindromic_length(i, 0, self.input_string)
            if diff > max_length:
                max_length = diff
                center = i
        left = center - max_length // 2
        right = center + max_length // 2
        return self.input_string[left:right]