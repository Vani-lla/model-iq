def exchange(lst1, lst2):
    if all(num % 2 == 0 for num in lst1):
        return "YES"
    elif all(num % 2 != 0 for num in lst2):
        return "YES"
    else:
        return "NO"

# Test cases
print(exchange([1, 2, 3, 4], [1, 2, 3, 4]))  # YES
print(exchange([1, 2, 3, 4], [1, 5, 3, 4]))  # NO