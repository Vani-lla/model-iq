from typing import List


def mean_absolute_deviation(numbers: List[float]) -> float:
    # Step 1: Calculate the mean of the input list of numbers
    mean = sum(numbers) / len(numbers)

    # Step 2: Compute the absolute differences between each number and the mean
    absolute_differences = [abs(x - mean) for x in numbers]

    # Step 3: Calculate the average of these absolute differences to get the Mean Absolute Deviation (MAD)
    mad = sum(absolute_differences) / len(absolute_differences)

    # Step 4: Return the MAD as the result
    return mad

# Example usage
if __name__ == '__main__':
    print(mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]))  # Output should be 1.0