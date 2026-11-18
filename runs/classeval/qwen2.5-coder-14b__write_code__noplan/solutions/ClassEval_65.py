class NumberWordFormatter:
    def __init__(self):
        self.NUMBER = ["", "ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE"]
        self.NUMBER_TEEN = ["TEN", "ELEVEN", "TWELVE", "THIRTEEN", "FOURTEEN", "FIFTEEN", "SIXTEEN", "SEVENTEEN", "EIGHTEEN", "NINETEEN"]
        self.NUMBER_TEN = ["", "TEN", "TWENTY", "THIRTY", "FORTY", "FIFTY", "SIXTY", "SEVENTY", "EIGHTY", "NINETY"]
        self.NUMBER_MORE = ["", "THOUSAND", "MILLION", "BILLION"]
        self.NUMBER_SUFFIX = ["k", "w", "", "m", "", "", "b", "", "", "t", "", "", "p", "", "", "e"]

    def format(self, x):
        if isinstance(x, float):
            integer_part, decimal_part = str(x).split('.')
            return self.format_string(integer_part) + " AND " + self.trans_two(decimal_part) + " ONLY"
        else:
            return self.format_string(str(x)) + " ONLY"

    def format_string(self, x):
        parts = []
        x = x.zfill(3 * ((len(x) + 2) // 3))
        for i in range(0, len(x), 3):
            part = x[i:i+3]
            if part != '000':
                parts.append(self.trans_three(part) + ' ' + self.parse_more(len(x) // 3 - i // 3 - 1))
        return ' '.join(parts)

    def trans_two(self, s):
        if int(s) < 10:
            return self.NUMBER[int(s)]
        elif int(s) < 20:
            return self.NUMBER_TEEN[int(s) - 10]
        else:
            return self.NUMBER_TEN[int(s[0]) - 1] + ('' if s[1] == '0' else ' ' + self.NUMBER[int(s[1])])

    def trans_three(self, s):
        if s[0] == '0':
            return self.trans_two(s[1:])
        else:
            return self.NUMBER[int(s[0])] + ' HUNDRED' + ('' if s[1:] == '00' else ' AND ' + self.trans_two(s[1:]))

    def parse_more(self, i):
        return self.NUMBER_MORE[i] if i < len(self.NUMBER_MORE) else ''