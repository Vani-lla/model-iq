class Manacher:
    def __init__(self, input_string) -> None:
        self.input_string = input_string

    def palindromic_length(self, center, diff, string):
        if center - diff < 0 or center + diff >= len(string) or string[center - diff] != string[center + diff]:
            return 0
        return 2 + self.palindromic_length(center, diff + 1, string)

    def palindromic_string(self):
        transformed_string = '#' + '#'.join(self.input_string) + '#'
        n = len(transformed_string)
        p = [0] * n
        center = right = 0
        for i in range(1, n - 1):
            mirror = 2 * center - i
            if i < right:
                p[i] = min(right - i, p[mirror])
            p[i] = self.palindromic_length(i, p[i], transformed_string)
            if i + p[i] > right:
                center, right = i, i + p[i]
        max_length = max(p)
        max_index = p.index(max_length)
        return self.input_string[(max_index - max_length) // 2:(max_index + max_length) // 2]