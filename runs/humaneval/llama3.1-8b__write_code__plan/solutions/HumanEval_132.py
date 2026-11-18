import re

def is_nested(string):
    opening_brackets = re.findall('[\[]', string)
    closing_brackets = re.findall('[\]]', string)
    if len(opening_brackets) < len(closing_brackets):
        return False
    pairs = 0
    for i in range(len(string) - 1):
        if string[i] == '[' and string[i + 1] == ']':
            pairs += 1
    return pairs > 1