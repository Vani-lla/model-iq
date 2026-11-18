class NumericEntityUnescaper:
    def __init__(self):
        pass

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
                        try:
                            num = int(entity[2:-1])
                            result += chr(num)
                            i = j + 1
                            continue
                        except ValueError:
                            pass
            result += string[i]
            i += 1
        return result

    @staticmethod
    def is_hex_char(char):
        return char.isdigit() or ('a' <= char <= 'f') or ('A' <= char <= 'F')
