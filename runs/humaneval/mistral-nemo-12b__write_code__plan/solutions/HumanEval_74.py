def calculate_total_chars(lst):
    return sum(len(s) for s in lst)

def total_match(lst1, lst2):
    total_chars_lst1 = calculate_total_chars(lst1)
    total_chars_lst2 = calculate_total_chars(lst2)

    if total_chars_lst1 < total_chars_lst2:
        return lst1
    elif total_chars_lst1 > total_chars_lst2:
        return lst2
    else:
        return lst1
