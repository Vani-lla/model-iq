def sorted_list_sum(lst):
    # Step 1: Filter out strings with odd lengths
    filtered_lst = [s for s in lst if len(s) % 2 == 0]
    
    # Step 2: Sort the list by length and then alphabetically
    sorted_lst = sorted(filtered_lst, key=lambda s: (len(s), s))
    
    # Step 3: Return the sorted list
    return sorted_lst