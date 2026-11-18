def exchange(lst1, lst2):
    if all(num % 2 == 0 for num in lst1):
        return "YES"
    odd_count = sum(1 for num in lst2 if num % 2 != 0)
    if odd_count >= len(lst1):
        return "YES"
    return "NO"