class AvgPartition:
    def __init__(self, lst, limit):
        self.lst = lst
        self.limit = limit
        if self.limit <= 0:
            raise ValueError('Number of partitions must be greater than 0')

    def setNum(self):
        block_size = len(self.lst) // self.limit
        remainder = len(self.lst) % self.limit
        return block_size, remainder

    def get(self, index):
        block_size, remainder = self.setNum()
        start = index * block_size + min(index, remainder)
        end = start + block_size
        return self.lst[start:end]