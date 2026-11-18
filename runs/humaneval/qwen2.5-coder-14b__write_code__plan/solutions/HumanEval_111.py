def histogram(test):
    # Step 1: Split the input string into a list of individual letters
    letters = test.split()
    
    # Step 2: Count the occurrences of each letter using a dictionary
    count_dict = {}
    for letter in letters:
        if letter in count_dict:
            count_dict[letter] += 1
        else:
            count_dict[letter] = 1
    
    # Step 3: Determine the maximum occurrence count
    if not count_dict:
        return {}
    max_count = max(count_dict.values())
    
    # Step 4: Collect all letters that have this maximum occurrence count
    result = {letter: count for letter, count in count_dict.items() if count == max_count}
    
    # Step 5: Return the result dictionary
    return result