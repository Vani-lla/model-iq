def string_xor(a: str, b: str) -> str:
    result = ''.join(str(int(x) ^ int(y)) for x, y in zip(a, b))
    return result