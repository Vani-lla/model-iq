from typing import List


def mean_absolute_deviation(numbers: List[float]) -> float:
    # Step 1: Calculate the mean of the input list of numbers
    mean = sum(numbers) / len(numbers)

    # Step 2: Compute the absolute difference between each number and the mean
    absolute_differences = [abs(x - mean) for x in numbers]

    # Step 3: Calculate the average of these absolute differences to get the Mean Absolute Deviation (MAD)
    mad = sum(absolute_differences) / len(absolute_differences)

    # Step 4: Return the MAD as the result
    return mad
