def pop(self, *a):
    if not self.lists:
        raise IndexError("pop from empty list")

    if len(a) == 0:
        # pop from the end (like Python's list)
        index = len(self) - 1
        item = self[index]
        del self[index]
        return item
    else:
        # pop from specific index
        index = a[0]
        item = self[index]
        del self[index]
        return item
