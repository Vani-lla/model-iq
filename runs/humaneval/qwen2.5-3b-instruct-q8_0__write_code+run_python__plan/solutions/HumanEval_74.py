def total_match(lst1, lst2):
    def total_chars(lst):
        return sum(len(word) for word in lst)
    chars_lst1 = total_chars(lst1)
    chars_lst2 = total_chars(lst2)
    if chars_lst1 == chars_lst2:
        return lst1
    elif chars_lst1 < chars_lst2:
        return lst1
    else:
        return lst2