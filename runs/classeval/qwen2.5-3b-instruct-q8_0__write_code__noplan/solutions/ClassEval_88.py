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
            result += ((x ** (2 * i)) / factorial(2 * i)) / factorial(2)
        return result

    def cos(self, x):
        return self.taylor(x, 50)

    def sin(self, x):
        return self.taylor(x, 50) * (pi / 180)

    def tan(self, x):
        return self.sin(x) / self.cos(x)