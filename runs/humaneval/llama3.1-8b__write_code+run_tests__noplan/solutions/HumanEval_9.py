from typing import List

def rolling_max(numbers: List[int]) -> List[int]:
    result = [numbers[0]]
    for i in range(1, len(numbers)):
        result.append(max(numbers[i], result[-1]))
    return result

# Test the function
print(rolling_max([1, 2, 3, 2, 3, 4, 2]))