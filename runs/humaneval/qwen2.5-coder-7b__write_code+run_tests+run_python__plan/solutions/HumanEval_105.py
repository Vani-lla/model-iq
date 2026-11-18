def by_length(arr):
    # Filter out numbers that are not between 1 and 9 inclusive
    filtered_numbers = [num for num in arr if 1 <= num <= 9]

    # Sort the filtered numbers
    sorted_numbers = sorted(filtered_numbers)

    # Reverse the sorted list
    reversed_numbers = sorted_numbers[::-1]

    # Replace each digit with its corresponding name
    number_to_name = {
        1: 'One',
        2: 'Two',
        3: 'Three',
        4: 'Four',
        5: 'Five',
        6: 'Six',
        7: 'Seven',
        8: 'Eight',
        9: 'Nine'
    }
    result = [number_to_name[num] for num in reversed_numbers]

    return result
