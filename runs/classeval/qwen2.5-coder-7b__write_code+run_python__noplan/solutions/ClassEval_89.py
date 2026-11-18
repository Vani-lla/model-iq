import random

class TwentyFourPointGame:
    def __init__(self) -> None:
        self.nums = []

    def _generate_cards(self):
        self.nums = [random.randint(1, 9) for _ in range(4)]

    def get_my_cards(self):
        self._generate_cards()
        return self.nums

    def answer(self, expression):
        return self.evaluate_expression(expression)

    def evaluate_expression(self, expression):
        try:
            result = eval(expression)
            return abs(result - 24) < 1e-6
        except Exception:
            return False

# Example usage
if __name__ == '__main__':
    game = TwentyFourPointGame()
    print(game.get_my_cards())
    ans = "4*3+6+6"
    print(game.answer(ans))
