class NumericEntityUnescaper:
    def __init__(self):
        pass

    @staticmethod
def is_hex_char(char):
    return char.isdigit() and int(char, 16) < 10

    def replace(self, string):
        result = []
        i = 0
        while i < len(string):
            if string[i] == '#':
                if i + 4 < len(string) and string[i+1:i+4].isdigit():
                    result.append(chr(int(string[i+1:i+4], 16)))
                    i += 4
                else:
                    result.append(string[i])
                    i += 1
            else:
                result.append(string[i])
                i += 1
        return ''.join(result)