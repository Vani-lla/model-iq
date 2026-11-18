import re

class NumericEntityUnescaper:
    def __init__(self):
        pass

    def replace(self, string):
        def replace_match(match):
            num = match.group(1)
            if num.startswith('x') or num.startswith('X'):
                return chr(int(num[1:], 16))
            else:
                return chr(int(num))
        return re.sub(r'&#(x?[0-9a-fA-F]+);', replace_match, string)

    @staticmethod
    def is_hex_char(char):
        return char in '0123456789abcdefABCDEF'