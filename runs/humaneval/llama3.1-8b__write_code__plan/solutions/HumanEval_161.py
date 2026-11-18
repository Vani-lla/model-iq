import string

def solve(s):
    result = []
    for char in s:
        if char.isalpha():
            result.append(char.swapcase())
        else:
            result.append(char)
    if any(char.isalpha() for char in s):
        return ''.join(result)
    else:
        return ''.join(result)[::-1]