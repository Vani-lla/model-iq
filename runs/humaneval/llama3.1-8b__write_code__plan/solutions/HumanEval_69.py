import collections

def search(lst):
    # Count the frequency of each integer
    freq = collections.Counter(lst)
    # Sort the list of integers
    sorted_lst = sorted(lst, reverse=True)
    # Iterate over the sorted list
    for num in sorted_lst:
        # Check if its frequency is greater than or equal to its value
        if freq[num] >= num:
            return num
    # If no such integer is found, return -1
    return -1
