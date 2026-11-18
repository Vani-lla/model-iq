from typing import List

def mean_absolute_deviation(numbers: List[float]) -> float:
    # Calculate the mean of the input list
    mean = sum(numbers) / len(numbers)

    # Calculate the absolute deviations
    absolute_deviations = [abs(num - mean) for num in numbers]

    # Calculate the average of the absolute deviations
    mad = sum(absolute_deviations) / len(absolute_deviations)

    return mad