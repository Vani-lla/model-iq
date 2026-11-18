def total_match(lst1, lst2):
    # Initialize a variable to keep track of the list with fewer total characters
    fewer_chars = lst1
    # Calculate the total number of characters in each list
    total_chars_lst1 = sum(len(s) for s in lst1)
    total_chars_lst2 = sum(len(s) for s in lst2)
    # Compare the total number of characters of both lists
    if total_chars_lst2 < total_chars_lst1:
        fewer_chars = lst2
    # Return the list with fewer total characters, or the first list if they are equal
    return fewer_chars