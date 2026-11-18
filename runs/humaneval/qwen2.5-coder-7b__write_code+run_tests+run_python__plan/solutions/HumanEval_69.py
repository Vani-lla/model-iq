def search(lst):
    # Step 1: Count the frequency of each integer
    frequency = {}
    for num in lst:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    # Step 2: Filter by frequency
    valid_integers = [num for num, freq in frequency.items() if freq >= num]

    # Step 3: Find the greatest integer
    if valid_integers:
        return max(valid_integers)
    else:
        return -1
