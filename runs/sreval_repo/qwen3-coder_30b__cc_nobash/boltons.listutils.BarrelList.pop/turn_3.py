def pop(self, *a):
    if not self.lists:
        raise IndexError("pop from empty list")

    if len(a) == 0:
        # pop from the end of the last list
        item = self.lists[-1].pop()
        # If the last list becomes empty after popping, remove it
        if not self.lists[-1]:
            self.lists.pop()
        return item
    elif len(a) == 1:
        # pop at specific index
        index = a[0]
        if index < 0:
            index += len(self)
        list_idx, rel_idx = self._translate_index(index)
        if list_idx is None:
            raise IndexError("pop index out of range")
        item = self.lists[list_idx].pop(rel_idx)
        # If the list becomes empty after popping, remove it
        if not self.lists[list_idx]:
            self.lists.pop(list_idx)
        return item
    else:
        raise TypeError("pop() takes 1 argument (%d given)" % len(a))
