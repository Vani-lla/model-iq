from math import pi, fabs

class TriCalculator:
    def __init__(self):
        pass

    def factorial(self, a):
        if a == 0:
            return 1
        else:
            return a * self.factorial(a - 1)

    def cos(self, x):
        n = 50
        x = x * pi / 180
        result = 1.0
        sign = 1
        for i in range(1, n + 1, 2):
            term = self.factorial(i) / (self.factorial(i // 2) ** 2) * (x ** i) / (2 ** i)
            result += sign * term
            sign *= -1
        return result

    def sin(self, x):
        n = 50
        x = x * pi / 180
        result = 0.0
        sign = 1
        for i in range(1, n + 1, 2):
            term = self.factorial(i) / (self.factorial(i // 2) ** 2) * (x ** i) / (2 ** i)
            result += sign * term
            sign *= -1
        return result

    def tan(self, x):
        return self.sin(x) / self.cos(x)

    def taylor(self, x, n):
        return self.cos(x)