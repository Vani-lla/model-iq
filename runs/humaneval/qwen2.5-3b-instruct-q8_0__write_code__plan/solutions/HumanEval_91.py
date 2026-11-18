def is_bored(S):
    # Split the input string into sentences based on '.', '?' or '!'
    sentences = S.split('. ') + S.split('! ') + S.split('? ')
    # Initialize a boredom counter to 0
    boredom_counter = 0
    # Iterate through each sentence
    for sentence in sentences:
        # Check if the sentence starts with 'I' (ignoring case)
        if sentence.lower().startswith('i'):
            # If true, increment the boredom counter
            boredom_counter += 1
    # Return the boredom counter
    return boredom_counter