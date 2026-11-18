class NumberWordFormatter:
    def __init__(self):
        self.NUMBER = ["", "ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE"]
        self.NUMBER_TEEN = ["TEN", "ELEVEN", "TWELVE", "THIRTEEN", "FOURTEEN", "FIFTEEN", "SIXTEEN", "SEVENTEEN", "EIGHTEEN", "NINETEEN"]
        self.NUMBER_TEN = ["TEN", "TWENTY", "THIRTY", "FORTY", "FIFTY", "SIXTY", "SEVENTY", "EIGHTY", "NINETY"]
        self.NUMBER_MORE = ["", "THOUSAND", "MILLION", "BILLION"]
        self.NUMBER_SUFFIX = ["k", "w", "", "m", "", "", "b", "", "", "t", "", "", "p", "", "", "e"]

    def trans_two(self, s):
        if int(s) < 10:
            return self.NUMBER[int(s)]
        elif 10 <= int(s) < 20:
            return self.NUMBER_TEEN[int(s) - 10]
        else:
            tens = int(s[0])
            ones = int(s[1])
            return self.NUMBER_TEN[tens - 1] + (" " + self.NUMBER[ones] if ones != 0 else "")

    def trans_three(self, s):
        hundreds = int(s[0])
        tens_ones = s[1:]
        if hundreds == 0:
            return self.trans_two(tens_ones)
        else:
            return self.NUMBER[hundreds] + " HUNDRED AND " + self.trans_two(tens_ones)

    def parse_more(self, i):
        if i == 0:
            return ""
        else:
            return self.NUMBER_MORE[i]

    def format(self, x):
        if isinstance(x, int):
            return self.format_string(str(x))
        elif isinstance(x, float):
            integer_part = int(x)
            decimal_part = int((x - integer_part) * 100)
            return self.format_string(str(integer_part)) + " AND " + self.format_string(str(decimal_part)) + " ONLY"

    def format_string(self, x):
        if len(x) <= 3:
            return self.trans_three(x)
        else:
            parts = [x[i:i+3] for i in range(0, len(x), 3)][::-1]
            result = []
            for i, part in enumerate(parts):
                if part != "000":
                    result.append(self.trans_three(part) + " " + self.parse_more(i))
            return " ".join(result[::-1]) + " ONLY"