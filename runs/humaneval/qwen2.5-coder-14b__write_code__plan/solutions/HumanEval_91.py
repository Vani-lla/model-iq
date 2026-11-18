def is_bored(S):
    import re
    
    # Split the string into sentences using '.', '?', and '!' as delimiters
    sentences = re.split(r'[.?!]', S)
    
    # Initialize the counter for boredoms
    boredom_count = 0
    
    # Iterate through each sentence
    for sentence in sentences:
        # Strip leading and trailing whitespace
        stripped_sentence = sentence.strip()
        
        # Check if the sentence starts with "I"
        if stripped_sentence.startswith("I "):
            boredom_count += 1
    
    return boredom_count