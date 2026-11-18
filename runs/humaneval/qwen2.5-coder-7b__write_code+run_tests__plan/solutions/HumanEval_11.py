from typing import List


def string_xor(a: str, b: str) -> str:
    result = []
    min_length = min(len(a), len(b))
    for i in range(min_length):
        result.append(str(int(a[i]) ^ int(b[i])))
    return ''.join(result)