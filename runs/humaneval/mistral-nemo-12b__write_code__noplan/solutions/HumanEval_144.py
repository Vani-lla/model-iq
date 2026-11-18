def simplify(x, n):
    num_x, den_x = map(int, x.split('/'))
    num_n, den_n = map(int, n.split('/'))
    result = num_x * den_n + num_n * den_x
    return result % den_x == 0