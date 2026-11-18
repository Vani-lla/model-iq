def vowels_count(s):
    # Initialize a counter variable to keep track of the number of vowels
    count = 0

    # Iterate through each character in the string s
    for char in s:
        # Check if the character is a vowel
        if char in 'aeiouAEIOU':
            count += 1
        # Check if the character is 'y' and it is the last character in the string
        elif char == 'y' and s == s[:-1] + char:
            count += 1

    # Return the counter as the result
    return count