from typing import List

def intersperse(numbers: List[int], delimiter: int) -> List[int]:
    result = []
    for i in range(len(numbers)):
        result.extend([numbers[i], delimiter])
    return result[:-1]

print(intersperse([], 4))
print(intersperse([1, 2, 3], 4))