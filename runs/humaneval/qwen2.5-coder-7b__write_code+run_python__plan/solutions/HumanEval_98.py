def count_upper(s):
    # Initialize a counter to zero
    counter = 0

    # Iterate over the string using a loop, checking each character at an even index
    for i in range(0, len(s), 2):
        char = s[i]

        # Check if the character is an uppercase vowel
        if char in 'AEIOU':
            counter += 1

    # Return the counter as the result
    return counter
