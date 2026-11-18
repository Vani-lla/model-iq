def how_many_times(string: str, substring: str) -> int:
    # Initialize the count of occurrences
    count = 0
    # Initialize the starting index for search
    start = 0

    # Loop through the string to find all occurrences of the substring
    while start < len(string):
        # Find the next occurrence of the substring
        pos = string.find(substring, start)
        if pos != -1:
            # If found, increment the count and move the start index forward
            count += 1
            start = pos + 1
        else:
            # If not found, break the loop
            break

    return count
