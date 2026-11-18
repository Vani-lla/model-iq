def exchange(lst1, lst2):
    # Check if there is at least one even number in lst2
    has_even_in_lst2 = any(x % 2 == 0 for x in lst2)
    
    # Check if all numbers in lst1 are already even
    all_even_in_lst1 = all(x % 2 == 0 for x in lst1)
    
    # If lst1 already has all even numbers, return "YES"
    if all_even_in_lst1:
        return "YES"
    
    # If there is at least one even number in lst2, we can exchange it with an odd number in lst1
    if has_even_in_lst2:
        return "YES"
    
    # Otherwise, it's not possible to make all numbers in lst1 even
    return "NO"