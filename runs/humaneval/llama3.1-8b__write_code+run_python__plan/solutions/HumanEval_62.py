def derivative(xs: list): 
    result = [] 
    for i in range(1, len(xs)): 
        result.append(xs[i] * i) 
    return result 

# Test cases 
print(derivative([3, 1, 2, 4, 5])) 
print(derivative([1, 2, 3]))