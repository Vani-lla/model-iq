def solve(s):
    if any(char.isalpha() for char in s):
        result = ''.join(char.swapcase() if char.isalpha() else char for char in s)
        return result
    else:
        return s[::-1]