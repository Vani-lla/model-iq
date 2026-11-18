import math


class TriCalculator:
    def __init__(self):
        pass

    def cos(self, x):
        n = int(x * math.pi / 180)
        return sum((-1)**i / self.factorial(2*i) for i in range(n))

    def factorial(self, a):
        if a == 0: return 1
        return a * self.factorial(a - 1)

    def taylor(self, x, n):
        n = int(x * math.pi / 180)
        return sum((-1)**i / self.factorial(2*i) for i in range(n))

    def sin(self, x):
        n = int(x * math.pi / 180)
        return sum((-1)**i / self.factorial(2*i + 1) for i in range(n))

    def tan(self, x):
        n = int(x * math.pi / 180)
        return self.sin(x) / self.cos(x)