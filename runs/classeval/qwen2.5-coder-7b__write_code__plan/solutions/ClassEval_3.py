import itertools

class ArrangementCalculator:
    def __init__(self, datas):
        self.datas = datas

    @staticmethod
    def factorial(n):
        if n == 0 or n == 1:
            return 1
        else:
            return n * ArrangementCalculator.factorial(n - 1)

    @staticmethod
    def count(n, m=None):
        if m is None or n == m:
            return ArrangementCalculator.factorial(n)
        else:
            return ArrangementCalculator.factorial(n) // ArrangementCalculator.factorial(n - m)

    @staticmethod
    def count_all(n):
        return sum(ArrangementCalculator.count(n, m) for m in range(1, n + 1))

    def select(self, m=None):
        if m is None:
            m = len(self.datas)
        return list(itertools.combinations(self.datas, m))

    def select_all(self):
        return list(itertools.chain.from_iterable(itertools.combinations(self.datas, m) for m in range(1, len(self.datas) + 1)))
