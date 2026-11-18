import math

def exchange(lst1, lst2):
    if all(num % 2 == 0 for num in lst1):
        return "YES"
    odd_in_lst1 = [num for num in lst1 if num % 2 != 0]
    odd_in_lst2 = [num for num in lst2 if num % 2 != 0]
    if len(odd_in_lst2) < len(odd_in_lst1):
        return "NO"
    lst1 = [num for num in lst1 if num % 2 == 0]
    lst2 = [num for num in lst2 if num % 2 == 0]
    for i in range(min(len(odd_in_lst1), len(odd_in_lst2))):
        lst1.append(odd_in_lst2[i])
        lst2.append(odd_in_lst1[i])
    if all(num % 2 == 0 for num in lst1):
        return "YES"
    return "NO"