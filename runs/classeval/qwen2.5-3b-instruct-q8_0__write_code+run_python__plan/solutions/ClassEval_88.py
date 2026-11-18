class TriCalculator:
    def __init__(self):
        pass

    def factorial(self, a):
        if a == 0:
            return 1
        else:
            return a * self.factorial(a - 1)

    def cos(self, x):
        pi = 3.141592653589793
        n = 50
        x = x * pi / 180
        result = 1.0
        sign = 1
        for i in range(1, n + 1, 2):
            term = self.factorial(i) / (self.factorial(i // 2) ** 2)
            result += sign * term * (x ** i) / self.factorial(i)
            sign *= -1
        return result

    def sin(self, x):
        pi = 3.141592653589793
        n = 50
        x = x * pi / 180
        result = 0.0
        sign = 1
        for i in range(1, n + 1, 2):
            term = self.factorial(i) / (self.factorial(i // 2) ** 2)
            result += sign * term * (x ** i) / self.factorial(i)
            sign *= -1
        return result

    def tan(self, x):
        return self.sin(x) / self.cos(x)

    def taylor(self, x, n):
        pi = 3.141592653589793
        x = x * pi / 180
        result = 1.0
        sign = 1
        for i in range(1, n + 1, 2):
            term = self.factorial(i) / (self.factorial(i // 2) ** 2)
            result += sign * term * (x ** i) / self.factorial(i)
            sign *= -1
        return result