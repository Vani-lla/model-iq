from typing import List

def string_xor(a: str, b: str) -> str:
    result = ''
    for i in range(max(len(a), len(b))):
        if i < len(a) and i < len(b):
            result += str(int(a[-1 - i]) ^ int(b[-1 - i]))
        elif i < len(a):
            result += str(int(a[-1 - i]))
        else:
            result = result[::-1]
            result += str(int(b[-1 - i]))
            result = result[::-1]
    return result[::-1]