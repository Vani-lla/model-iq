def exchange(lst1, lst2):
    # Check if all elements in lst1 are even
    def all_even(lst):
        return all(num % 2 == 0 for num in lst)

    # Check if lst2 has enough odd numbers to make all elements in lst1 even
    def enough_odd(lst2):
        return len([num for num in lst2 if num % 2 != 0]) >= len([num for num in lst1 if num % 2 != 0])

    # Determine if it's possible to make all elements in lst1 even by exchanging elements with lst2
    return all_even(lst1) or enough_odd(lst2)

print(exchange([1, 2, 3, 4], [1, 2, 3, 4]))