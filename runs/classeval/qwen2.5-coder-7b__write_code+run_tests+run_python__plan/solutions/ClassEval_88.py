from math import pi, fabs


class TriCalculator:
    def __init__(self):
        pass

    def factorial(self, a):
        if a == 0:
            return 1
        else:
            return a * self.factorial(a - 1)

    def taylor(self, x, n):
        result = 0
        for i in range(n + 1):
            term = ((-1) ** i) * (self.factorial(i) / (self.factorial(2 * i) * self.factorial(i))) * (pi * x / 180) ** (2 * i)
            result += term
        return result

    def cos(self, x):
        return self.taylor(x, 50)

    def sin(self, x):
        return self.taylor(x, 50)

    def tan(self, x):
        return self.sin(x) / self.cos(x)
