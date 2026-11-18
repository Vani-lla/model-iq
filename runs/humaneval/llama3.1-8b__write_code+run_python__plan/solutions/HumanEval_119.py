def match_parens(lst):
    open_count = lst[0].count('(') + lst[1].count('(')
    close_count = lst[0].count(')') + lst[1].count(')')

    if open_count == close_count:
        return 'Yes'

    if abs(open_count - close_count) == 1:
        return 'Yes'

    if open_count > close_count and lst[0].count('(') == 1:
        return 'Yes'

    if close_count > open_count and lst[1].count(')') == 1:
        return 'Yes'

    return 'No'