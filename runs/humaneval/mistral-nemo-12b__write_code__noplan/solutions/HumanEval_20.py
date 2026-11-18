from typing import List, Tuple

def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    diff = [abs(numbers[i] - numbers[i + 1]) for i in range(len(numbers) - 1)]
    min_diff = min(diff)
    idx = diff.index(min_diff)
    return (numbers[idx], numbers[idx + 1])

if __name__ == '__main__':
    import doctest
    doctest.testmod()
