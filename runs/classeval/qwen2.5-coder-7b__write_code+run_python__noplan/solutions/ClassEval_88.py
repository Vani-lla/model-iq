from math import pi, fabs


class TriCalculator:
    def __init__(self):
        pass

    def cos(self, x):
        radians = x * pi / 180
        result = 1.0
        term = 1.0
        n = 0
        while n < 50:
            term *= -radians * radians / ((2 * n + 2) * (2 * n + 1))
            result += term
            n += 1
        return result

    def factorial(self, a):
        if a == 0:
            return 1
        else:
            return a * self.factorial(a - 1)

    def taylor(self, x, n):
        radians = x * pi / 180
        result = 0.0
        for i in range(n + 1):
            result += ((-1) ** i) * (radians ** (2 * i)) / self.factorial(2 * i)
        return result

    def sin(self, x):
        radians = x * pi / 180
        result = 0.0
        term = radians
        n = 1
        while n < 50:
            term *= -radians * radians / ((2 * n) * (2 * n - 1))
            result += term
            n += 1
        return result

    def tan(self, x):
        return self.sin(x) / self.cos(x)