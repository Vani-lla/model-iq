class CombinationCalculator:
    def __init__(self, datas: List[str]):
        self.datas = datas

    @staticmethod
def count(n: int, m: int) -> int:
    return math.comb(n, m)

    @staticmethod
def count_all(n: int) -> int:
    return math.comb(n, n)

    def select(self, m: int) -> List[List[str]]:
        if m > len(self.datas):
            return []
        combinations = []
        self._select(0, [None] * m, 0, combinations)
        return combinations

    def select_all(self) -> List[List[str]]:
        if len(self.datas) == 0:
            return []
        combinations = []
        self._select(0, [None] * len(self.datas), 0, combinations)
        return combinations

    def _select(self, dataIndex: int, resultList: List[str], resultIndex: int, result: List[List[str]]):
        if resultIndex == len(resultList):
            result.append(list(resultList))
            return
        for i in range(dataIndex, len(self.datas)):
            resultList[resultIndex] = self.datas[i]
            self._select(i + 1, resultList, resultIndex + 1, result)