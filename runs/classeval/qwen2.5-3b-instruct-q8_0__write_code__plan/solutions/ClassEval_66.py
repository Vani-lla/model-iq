class NumericEntityUnescaper:
    def __init__(self):
        pass

    def replace(self, string):
        def is_hex_char(char):
            return char.isdigit() and int(char) < 10
        return ''.join([chr(int(entity[2:-1], 16)) if entity.startswith('#x') else entity for entity in string.split('&') if entity.startswith('#')])

    @staticmethod
def is_hex_char(char):
    return char.isdigit() and int(char) < 10