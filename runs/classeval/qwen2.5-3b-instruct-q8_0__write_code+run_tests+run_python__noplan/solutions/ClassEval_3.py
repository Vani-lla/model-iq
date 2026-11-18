class ArrangementCalculator:
    def __init__(self, datas):
        self.datas = datas

    @staticmethod
def count(n, m=None):
    if m is None:
        m = n
    if m == n:
        return n
    return n * count(n - 1, m - 1)

    @staticmethod
def count_all(n):
    return sum(count(n, m) for m in range(1, n + 1))

    def select(self, m=None):
        if m is None:
            m = len(self.datas)
        return list(itertools.permutations(self.datas, m))

    def select_all(self):
        return [list(permutation) for permutation in itertools.permutations(self.datas)]

    @staticmethod
def factorial(n):
    return count(n, n)