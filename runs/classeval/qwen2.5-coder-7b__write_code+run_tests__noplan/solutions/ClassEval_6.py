import math

class AvgPartition:
    def __init__(self, lst, limit):
        self.lst = lst
        self.limit = limit
        if limit <= 0:
            raise ValueError('The number of partitions must be greater than 0')

    def setNum(self):
        n = len(self.lst)
        block_size = n // self.limit
        remainder = n % self.limit
        return block_size, remainder

    def get(self, index):
        block_size, remainder = self.setNum()
        if index >= self.limit:
            raise IndexError('Index out of range')
        start = index * block_size + min(index, remainder)
        end = start + block_size + (1 if index < remainder else 0)
        return self.lst[start:end]