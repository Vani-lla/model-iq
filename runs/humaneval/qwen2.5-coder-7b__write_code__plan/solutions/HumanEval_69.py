def search(lst):
    # Initialize a dictionary to count the frequency of each integer in the list
    frequency = {}

    # Iterate through the list to populate the frequency dictionary
    for num in lst:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    # Initialize a variable to store the result, initially set to -1
    result = -1

    # Iterate through the dictionary to check each integer and its frequency
    for num, freq in frequency.items():
        # For each integer, check if its frequency is greater than or equal to the integer itself
        if freq >= num and num > result:
            result = num

    # Return the result after checking all integers
    return result