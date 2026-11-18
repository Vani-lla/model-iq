def anti_shuffle(s):
    # Initialize an empty list to store the processed words
    result = []

    # Split the input string into a list of words
    words = s.split()

    # For each word in the list:
    for word in words:
        # Sort the characters of the word in ascending order based on their ASCII values
        sorted_word = ''.join(sorted(word))
        # Append the sorted word to the result list
        result.append(sorted_word)

    # Reconstruct the string from the result list, maintaining the original order of words and spaces
    result_str = ' '.join(result)

    # Return the reconstructed string
    return result_str