def add_elements(arr, k):
    return sum(x for x in arr[:k] if 10 <= abs(x) < 100)

# Test the function
print(add_elements([111,21,3,4000,5,6,7,8,9], 4))