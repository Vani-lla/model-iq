from typing import List


def string_xor(a: str, b: str) -> str:
    if len(a) != len(b):
        raise ValueError('Strings must be of the same length')
    result = ''
    for char_a, char_b in zip(a, b):
        result += str(int(char_a) ^ int(char_b))
    return result
