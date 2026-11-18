def sorted_list_sum(lst):
    # Filter out strings with odd lengths
    filtered_lst = [s for s in lst if len(s) % 2 == 0]
    
    # Sort the remaining strings by length and then alphabetically
    sorted_lst = sorted(filtered_lst, key=lambda s: (len(s), s))
    
    return sorted_lst