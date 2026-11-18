def will_it_fly(q, w):
    # Check if the list q is a palindrome
    if q != q[::-1]:
        return False

    # Calculate the sum of the elements in the list q
    total_weight = sum(q)

    # Compare the sum with the maximum possible weight w
    if total_weight <= w:
        return True
    else:
        return False
