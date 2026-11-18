def solve(s):
    result = ''
    for char in s:
        if char.isalpha():
            result += char.swapcase()
        else:
            result += char
    if not result[::isalpha()].isalpha():
        result = result[::-1]
    return result