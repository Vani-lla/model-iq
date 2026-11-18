class Words2Numbers:
    def __init__(self):
        self.numwords = {}
        self.units = [
            "zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
            "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
            "sixteen", "seventeen", "eighteen", "nineteen",
        ]
        self.tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
        self.scales = ["hundred", "thousand", "million", "billion", "trillion"]

        self.numwords["and"] = (1, 0)
        for idx, word in enumerate(self.units):
            self.numwords[word] = (1, idx)
        for idx, word in enumerate(self.tens):
            self.numwords[word] = (1, idx * 10)
        for idx, word in enumerate(self.scales):
            self.numwords[word] = (10 ** (idx * 3 or 2), 0)

        self.ordinal_words = {'first': 1, 'second': 2, 'third': 3, 'fifth': 5, 'eighth': 8, 'ninth': 9, 'twelfth': 12}
        self.ordinal_endings = [('ieth', 'y'), ('th', '')]

    def is_valid_input(self, textnum):
        words = textnum.split()
        for word in words:
            if word not in self.numwords and word not in self.ordinal_words and word not in self.scales:
                return False
        return True

    def text2int(self, textnum):
        textnum = textnum.replace('-', ' ').replace(',', '').replace('.', '').replace('/', ' ').replace('  ', ' ').strip()
        words = textnum.split()
        result = 0
        current = 0
        scale = 1
        for word in reversed(words):
            if word in self.numwords:
                num, mult = self.numwords[word]
                current += num * mult
                if mult == 100:
                    scale *= mult
                elif mult >= 10:
                    current *= mult
                else:
                    result += current * scale
                    current = 0
                    scale = 1
            elif word in self.ordinal_words:
                result += self.ordinal_words[word]
        result += current * scale
        return str(result)
