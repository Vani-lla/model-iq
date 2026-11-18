def exchange(lst1, lst2):
    return 'YES' if all(num % 2 == 0 for num in lst1) else 'NO'
print(exchange([1, 2, 3, 4], [1, 2, 3, 4]))
print(exchange([1, 2, 3, 4], [1, 5, 3, 4]))