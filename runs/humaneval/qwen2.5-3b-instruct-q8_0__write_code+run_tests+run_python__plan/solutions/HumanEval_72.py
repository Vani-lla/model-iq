def will_it_fly(q, w):
    # Check if the list q is a palindrome
    if q != q[::-1]:
        return False
    # Calculate the sum of the elements in q
    if sum(q) > w:
        return False
    # The list is balanced and the sum is less than or equal to w
    return True