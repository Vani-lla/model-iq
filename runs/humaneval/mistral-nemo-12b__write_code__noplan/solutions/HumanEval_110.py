def exchange(lst1, lst2):
    even_count = sum(1 for num in lst1 if num % 2 == 0)
    odd_count = sum(1 for num in lst2 if num % 2 == 0)
    if even_count >= len(lst1):
        return "YES"
    elif odd_count >= len(lst2):
        return "YES"
    else:
        return "NO"

