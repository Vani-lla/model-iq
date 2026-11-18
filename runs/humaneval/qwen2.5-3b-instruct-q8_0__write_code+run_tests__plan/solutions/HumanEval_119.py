def match_parens(lst):
    total_parentheses = sum(lst)
    if total_parentheses % 2 != 0:
        return 'No'
    if lst[0] == ')' or lst[1] == '(':
        return 'No'
    balanced = True
    for i in range(len(lst)):
        if lst[i] == '(':
            count = 0
            for j in range(i+1, len(lst)):
                if lst[j] == '(':
                    count += 1
                elif lst[j] == ')':
                    count -= 1
                if count < 0:
                    balanced = False
                    break
        if not balanced:
            break
    return 'Yes' if balanced else 'No'