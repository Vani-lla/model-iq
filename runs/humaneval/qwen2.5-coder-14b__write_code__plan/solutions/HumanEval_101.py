def words_string(s):
    # Step 1: Normalize the delimiters
    s = s.replace(',', ' ')
    
    # Step 2: Split the string into words
    words = s.split()
    
    # Step 3: Filter out any empty strings (though split() should handle this)
    words = [word for word in words if word]
    
    # Step 4: Return the result
    return words