def median(l: list):
    # List of numbers
    numbers = l
    # Sort the list
    numbers.sort()
    # Check if the length of the list is odd or even
    length = len(numbers)
    if length % 2 == 0:
        # If even, return the average of the two middle numbers
        return (numbers[length//2 - 1] + numbers[length//2]) / 2
    else:
        # If odd, return the middle number
        return numbers[length//2]