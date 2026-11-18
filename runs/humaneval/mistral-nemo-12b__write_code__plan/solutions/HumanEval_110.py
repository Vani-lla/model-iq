def exchange(lst1, lst2):
    if not lst1 or not lst2:
        return "NO"

    even_count = 0
    odd_count = 0

    for num in lst1:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    if even_count > odd_count:
        return "YES"
    elif even_count < odd_count:
        return "NO"

    for num in lst2:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    return "YES" if even_count > odd_count else "NO"
