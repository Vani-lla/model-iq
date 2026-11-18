from typing import List
def mean_absolute_deviation(numbers: List[float]) -> float:
    numbers_mean = sum(numbers) / len(numbers)
    return sum(abs(x - numbers_mean) for x in numbers) / len(numbers)