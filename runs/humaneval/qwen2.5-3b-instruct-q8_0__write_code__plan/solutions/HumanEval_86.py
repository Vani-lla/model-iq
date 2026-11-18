def anti_shuffle(s):
    # Initialize an empty list to store the processed words
    processed_words = []

    # Iterate through each word in the input string s
    for word in s.split():
        # For each word, sort its characters in ascending order based on ASCII value
        sorted_word = ''.join(sorted(word))
        # Join the sorted words back into a single string, maintaining the original order of words and spaces
        processed_words.append(sorted_word)

    # Return the resulting string
    return ' '.join(processed_words)