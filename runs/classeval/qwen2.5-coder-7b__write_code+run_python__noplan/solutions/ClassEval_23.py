import math
from typing import List

class CombinationCalculator:
    def __init__(self, datas: List[str]):
        self.datas = datas

    @staticmethod
    def count(n: int, m: int) -> int:
        if m > n:
            return 0
        return math.comb(n, m)

    @staticmethod
    def count_all(n: int) -> int:
        if n > 63:
            return float('inf')
        return sum(2**i for i in range(n+1)) - 1

    def select(self, m: int) -> List[List[str]]:
        return list(itertools.combinations(self.datas, m))

    def select_all(self) -> List[List[str]]:
        return list(itertools.chain.from_iterable(itertools.combinations(self.datas, r) for r in range(1, len(self.datas)+1)))

    def _select(self, dataIndex: int, resultList: List[str], resultIndex: int, result: List[List[str]]):
        if resultIndex == len(resultList):
            result.append(resultList[:])
            return
        for i in range(dataIndex, len(self.datas)):
            resultList[resultIndex] = self.datas[i]
            self._select(i + 1, resultList, resultIndex + 1, result)
