from typing import List

def mean_absolute_deviation(numbers: List[float]) -> float:
    # Calculate the mean of the input list
    mean = sum(numbers) / len(numbers)

    # Calculate the absolute differences
    absolute_differences = [abs(num - mean) for num in numbers]

    # Calculate the sum of the absolute differences
    sum_of_absolute_differences = sum(absolute_differences)

    # Calculate the Mean Absolute Deviation
    mad = sum_of_absolute_differences / len(numbers)

    return mad