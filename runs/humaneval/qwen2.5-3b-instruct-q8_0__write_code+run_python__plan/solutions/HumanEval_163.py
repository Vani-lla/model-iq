def check(a, b, expected):
    result = generate_integers(a, b)
    if result == expected:
        print(f'Correct! For a={a} and b={b}, the even digits are {result}.')
    else:
        print(f'Incorrect! For a={a} and b={b}, got {result}, but expected {expected}.')
    print('---')
check(2, 8, [2, 4, 6, 8])
check(8, 2, [2, 4, 6, 8])
check(10, 14, [])