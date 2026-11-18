def reverse_delete(s, c):
    # Step 1: Identify characters to remove
    chars_to_remove = set(c)

    # Step 2: Filter characters
    filtered_s = ''.join(char for char in s if char not in chars_to_remove)

    # Step 3: Check Palindrome
    is_palindrome = filtered_s == filtered_s[::-1]

    # Step 4: Return Result
    return (filtered_s, is_palindrome)