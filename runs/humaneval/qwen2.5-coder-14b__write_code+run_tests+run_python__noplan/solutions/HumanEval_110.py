def exchange(lst1, lst2):
    # Check if lst1 already contains only even numbers
    if all(x % 2 == 0 for x in lst1):
        return "YES"
    
    # Check if there is at least one even number in lst2
    if any(x % 2 == 0 for x in lst2):
        return "YES"
    
    # If lst1 contains odd numbers and lst2 contains no even numbers, return "NO"
    return "NO"