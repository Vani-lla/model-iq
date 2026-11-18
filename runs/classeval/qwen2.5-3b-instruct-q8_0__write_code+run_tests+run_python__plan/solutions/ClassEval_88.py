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
        x = x * pi / 180
        n = 50
        sum = 0
        for i in range(n):
            sum += self.taylor(x, i) / self.factorial(2 * i)
        return sum

    def taylor(self, x, n):
        pi = 3.141592653589793
        x = x * pi / 180
        sum = 0
        for i in range(n):
            sum += ((-1) ** i) * (x ** (2 * i)) / self.factorial(2 * i)
        return sum

    def sin(self, x):
        pi = 3.141592653589793
        x = x * pi / 180
        n = 50
        sum = 0
        for i in range(n):
            sum += self.taylor(x, i) / self.factorial(2 * i + 1)
        return sum

    def tan(self, x):
        pi = 3.141592653589793
        x = x * pi / 180
        return self.sin(x) / self.cos(x)