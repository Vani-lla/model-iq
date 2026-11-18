class CombinationCalculator:
    def __init__(self, datas: List[str]):
        self.datas = datas

    @staticmethod
def count(n: int, m: int) -> int:
    return math.comb(n, m)

    @staticmethod
def count_all(n: int) -> int:
    return math.comb(n, n)

    def _select(self, dataIndex: int, resultList: List[str], resultIndex: int, result: List[List[str]]):
        if resultIndex == len(resultList):
            result.append(resultList[:])
            return
        for i in range(dataIndex, len(self.datas)):
            resultList[resultIndex] = self.datas[i]
            self._select(i + 1, resultList, resultIndex + 1, result)
        return

    def select(self, m: int) -> List[List[str]]:
        if m > len(self.datas):
            return []
        resultList = [None] * m
        result = []
        self._select(0, resultList, 0, result)
        return result

    def select_all(self) -> List[List[str]]:
        return self.select(len(self.datas))
