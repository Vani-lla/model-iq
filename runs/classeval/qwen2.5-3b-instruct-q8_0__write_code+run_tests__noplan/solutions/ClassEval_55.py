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
        return self.palindromic_length(left - 1, diff - 2, string) + 2

    def palindromic_string(self):
        max_length = 0
        center = 0
        for i in range(len(self.input_string) * 2):
            if i % 2 == 0:
                left = i // 2 - 1
                right = i // 2 + 1
                while left >= 0 and right < len(self.input_string) and self.input_string[left] == self.input_string[right]:
                    left -= 1
                    right += 1
                if right - left - 1 > max_length:
                    max_length = right - left - 1
                    center = i // 2
            else:
                left = (i - 1) // 2
                right = (i - 1) // 2 + 1
                while left >= 0 and right < len(self.input_string) and self.input_string[left] == self.input_string[right]:
                    left -= 1
                    right += 1
                if right - left - 1 > max_length:
                    max_length = right - left - 1
                    center = (i - 1) // 2
        return self.input_string[center - max_length: center + max_length]