class NumericEntityUnescaper:
    def __init__(self):
        pass

    def replace(self, string):
        import html
        return html.unescape(string)

    @staticmethod
def is_hex_char(char):
    import re
    return bool(re.match(r'[0-9a-fA-F]', char))
