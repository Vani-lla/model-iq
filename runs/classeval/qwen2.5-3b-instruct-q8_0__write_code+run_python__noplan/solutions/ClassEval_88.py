class TriCalculator:
    def __init__(self):
        pass

    def cos(self, x):
        return sum((-1)**i / self.factorial(2*i) for i in range(n := int(x * pi / 180)))

    def factorial(self, a):
        if a == 0: return 1
        return a * self.factorial(a - 1)

    def taylor(self, x, n):
        return sum((-1)**i / self.factorial(2*i) for i in range(n))

    def sin(self, x):
        return sum((-1)**i / self.factorial(2*i + 1) for i in range(n := int(x * pi / 180)))

    def tan(self, x):
        return self.sin(x) / self.cos(x)