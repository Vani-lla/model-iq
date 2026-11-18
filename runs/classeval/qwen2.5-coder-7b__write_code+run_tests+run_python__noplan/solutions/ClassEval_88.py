from math import pi, fabs


class TriCalculator:
    def __init__(self):
        pass

    def cos(self, x):
        radians = x * pi / 180
        result = 0
        for n in range(0, 50, 2):
            result += ((-1) ** (n // 2)) * (radians ** n) / self.factorial(n)
        return result

    def factorial(self, a):
        if a == 0:
            return 1
        else:
            return a * self.factorial(a - 1)

    def taylor(self, x, n):
        radians = x * pi / 180
        result = 0
        for i in range(n + 1):
            result += ((-1) ** i) * (radians ** (2 * i)) / self.factorial(2 * i)
        return result

    def sin(self, x):
        radians = x * pi / 180
        result = 0
        for n in range(0, 50, 2):
            result += ((-1) ** (n // 2)) * (radians ** (n + 1)) / self.factorial(n + 1)
        return result

    def tan(self, x):
        return self.sin(x) / self.cos(x)