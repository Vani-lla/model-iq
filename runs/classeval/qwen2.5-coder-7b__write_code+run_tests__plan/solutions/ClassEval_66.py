class NumericEntityUnescaper:

    def __init__(self):
        pass

    @staticmethod
    def is_hex_char(char):
        return char.isdigit() or char.lower() in 'abcdef'

    def replace(self, string):
        result = []
        i = 0
        while i < len(string):
            if string[i:i+2] == "&#":
                j = i + 2
                while j < len(string) and NumericEntityUnescaper.is_hex_char(string[j]):
                    j += 1
                if j < len(string) and string[j] == ";":
                    entity = string[i+2:j]
                    result.append(chr(int(entity, 10)))
                    i = j + 1
                else:
                    result.append(string[i])
                    i += 1
            else:
                result.append(string[i])
                i += 1
        return ''.join(result)
