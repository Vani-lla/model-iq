def exchange(lst1, lst2):
    # Check if there are enough even numbers in both lists combined to make lst1 all even
    even_count = sum(1 for num in lst1 if num % 2 == 0) + sum(1 for num in lst2 if num % 2 == 0)
    if even_count >= len(lst1):
        return "YES"
    else:
        return "NO"