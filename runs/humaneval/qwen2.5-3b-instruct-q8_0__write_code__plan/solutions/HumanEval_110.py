def exchange(lst1, lst2):
    odd_count = sum(1 for num in lst1 if num % 2 != 0)
    for num in lst2:
        if num % 2 != 0 and odd_count > 0:
            lst1[lst1.index(next(num for num in lst1 if num % 2 != 0))] = num
            odd_count -= 1
    return 'YES' if odd_count == 0 else 'NO'