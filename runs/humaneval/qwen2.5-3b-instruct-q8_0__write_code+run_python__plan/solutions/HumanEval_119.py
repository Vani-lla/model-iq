def match_parentheses(lst):
    # Check if the total number of '(' and ')' in the list is equal.
    if sum(lst.count('(') for _ in lst) != sum(lst.count(')') for _ in lst):
        return 'No'
    # If the total number is equal, check if the list can be rearranged to form a balanced string.
    balanced = True
    for i in range(len(lst[0])):
        if lst[0][i] != '(' or lst[1][i] != ')':
            balanced = False
    return 'Yes' if balanced else 'No'