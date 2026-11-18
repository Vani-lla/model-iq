from typing import List
def string_xor(a: str, b: str) -> str:
    a_list = [int(bit) for bit in a]
    b_list = [int(bit) for bit in b]
    xor_result = [str(a ^ b) for a, b in zip(a_list, b_list)]
    return ''.join(xor_result)