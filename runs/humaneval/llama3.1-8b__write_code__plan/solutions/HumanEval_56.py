import re

def correct_bracketing(brackets: str):
    opening_count = brackets.count('<')
    closing_count = brackets.count('>')
    return opening_count == closing_count
