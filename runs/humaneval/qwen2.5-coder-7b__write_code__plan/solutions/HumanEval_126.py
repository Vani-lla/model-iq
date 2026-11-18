def is_sorted(lst):
    # Initialize a dictionary to count occurrences of each number
    count = {}

    # Iterate through the list to check if it is sorted and count occurrences
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            return False
        if lst[i] in count:
            count[lst[i]] += 1
            if count[lst[i]] > 1:
                return False
        else:
            count[lst[i]] = 1

    # Check the last element separately
    if lst[-1] in count:
        count[lst[-1]] += 1
        if count[lst[-1]] > 1:
            return False

    return True