def even_odd_count(num):
    num = abs(num)
    num_str = str(num)
    even_count = 0
    odd_count = 0
    
    for char in num_str:
        digit = int(char)
        if digit % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    
    return (even_count, odd_count)