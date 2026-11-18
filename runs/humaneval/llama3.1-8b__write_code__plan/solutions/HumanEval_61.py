import re

def correct_bracketing(brackets: str):
    opening_brackets = re.findall('\(', brackets)
    closing_brackets = re.findall('\)', brackets)
    return len(opening_brackets) == len(closing_brackets)
