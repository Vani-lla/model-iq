def exchange(lst1, lst2):
    # Check if all elements in lst1 are even
    if all(x % 2 == 0 for x in lst1):
        return 'YES'
    # Check if there are any even numbers in lst2
    if any(x % 2 == 0 for x in lst2):
        return 'YES'
    else:
        return 'NO'