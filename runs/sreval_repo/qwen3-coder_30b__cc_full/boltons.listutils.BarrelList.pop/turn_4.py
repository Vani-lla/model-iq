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
        # Validate index is within bounds
        if index < 0:
            index += len(self)
        if index < 0 or index >= len(self):
            raise IndexError("pop index out of range")

        item = self[index]
        del self[index]
        return item
