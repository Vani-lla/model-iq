from math import pi, fabs


class TriCalculator:
    def __init__(self):
        pass

    def cos(self, x):
        x_rad = x * pi / 180
        result = 1.0
        for n in range(1, 50):
            result += (-1) ** n * (x_rad ** (2 * n)) / self.factorial(2 * n)
        return result

    def factorial(self, a):
        if a == 0:
            return 1
        else:
            return a * self.factorial(a - 1)

    def taylor(self, x, n):
        x_rad = x * pi / 180
        result = 0.0
        for i in range(n + 1):
            result += ((-1) ** i) * (x_rad ** (2 * i)) / self.factorial(2 * i)
        return result

    def sin(self, x):
        x_rad = x * pi / 180
        result = 0.0
        for n in range(1, 50):
            result += (-1) ** (n - 1) * (x_rad ** (2 * n - 1)) / self.factorial(2 * n - 1)
        return result

    def tan(self, x):
        return self.sin(x) / self.cos(x)