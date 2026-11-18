class NumericEntityUnescaper:
    def __init__(self):
        pass

    @staticmethod
    def is_hex_char(char):
        return char.isdigit() or (char.lower() >= 'a' and char.lower() <= 'f')

    def replace(self, string):
        result = ''
        i = 0
        while i < len(string):
            if string[i] == '&':
                j = i + 1
                while j < len(string) and string[j] != ';':
                    j += 1
                if j < len(string) and string[j] == ';':
                    entity = string[i:j+1]
                    if entity.startswith('&#') and entity.endswith(';'):
                        numeric_part = entity[2:-1]
                        if numeric_part.isdigit():
                            result += chr(int(numeric_part))
                            i = j + 1
                            continue
                        elif numeric_part.startswith('x') and all(self.is_hex_char(c) for c in numeric_part[1:]):
                            result += chr(int(numeric_part[1:], 16))
                            i = j + 1
                            continue
            result += string[i]
            i += 1
        return result
