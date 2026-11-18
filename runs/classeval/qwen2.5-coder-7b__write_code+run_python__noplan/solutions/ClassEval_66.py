import re

class NumericEntityUnescaper:
    def __init__(self):
        pass

    def replace(self, string):
        return re.sub(r'&#(\d+);', lambda m: chr(int(m.group(1))), string)

    @staticmethod
    def is_hex_char(char):
        return char.isdigit() or (char.lower() >= 'a' and char.lower() <= 'f')
