def reverse_delete(s, c):
    result = []
    for char in s:
        if char not in c:
            result.append(char)
    reversed_result = result[::-1]
    return (''.join(reversed_result), result == reversed_result[::-1])