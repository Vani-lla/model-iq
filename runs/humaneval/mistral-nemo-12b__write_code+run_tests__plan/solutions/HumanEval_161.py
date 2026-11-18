def solve(s):
    result = ''
    for c in s:
        if c.isalpha():
            result += c.swapcase()
        else:
            result += c
    if not any(c.isalpha() for c in result):
        return result[::-1]
    return result
