def exchange(lst1, lst2):
    # Check if all elements in lst1 are already even
    if all(x % 2 == 0 for x in lst1):
        return "YES"

    # Count the number of even numbers in lst1 and the number of odd numbers in lst2
    even_count_lst1 = sum(1 for x in lst1 if x % 2 == 0)
    odd_count_lst2 = sum(1 for x in lst2 if x % 2 != 0)

    # If the number of even numbers in lst1 plus the number of odd numbers in lst2 is at least the length of lst1, return "YES"
    if even_count_lst1 + odd_count_lst2 >= len(lst1):
        return "YES"

    # Otherwise, return "NO"
    return "NO"