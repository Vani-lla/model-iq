def starts_one_ends(n):
    # Step 1: Count numbers starting with 1
    count_starting = n * 10**(n-1)

    # Step 2: Count numbers ending with 1
    count_ending = n * 10**(n-1)

    # Step 3: Count numbers starting and ending with 1
    count_starting_ending = n * 10**(n-2)

    # Step 4: Subtract to avoid double counting
    result = count_starting + count_ending - count_starting_ending

    return result