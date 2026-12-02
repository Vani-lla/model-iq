def pop(self, *a):
    if not self.lists:
        raise IndexError("pop from empty list")

    if len(a) == 0:
        # pop from the end
        if not self.lists[-1]:
            # If the last list is empty, find the last non-empty list
            for i in range(len(self.lists) - 1, -1, -1):
                if self.lists[i]:
                    list_idx = i
                    break
            else:
                raise IndexError("pop from empty list")
        else:
            list_idx = len(self.lists) - 1

        item = self.lists[list_idx].pop()
        # Clean up empty lists at the end
        while self.lists and not self.lists[-1]:
            self.lists.pop()
        return item
    else:
        # pop from specific index
        index = a[0]
        list_idx, rel_idx = self._translate_index(index)
        if list_idx is None:
            raise IndexError("pop index out of range")
        item = self.lists[list_idx].pop(rel_idx)
        # Clean up empty lists at the end
        while self.lists and not self.lists[-1]:
            self.lists.pop()
        return item
