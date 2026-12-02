def pop(self, *a):
    """Remove and return item at index (default last).

    Args:
        index: The index of the item to remove. If not specified, removes
               and returns the last item.

    Returns:
        The removed item.

    Raises:
        IndexError: If list is empty or index is out of range.
    """
    if not self.lists:
        raise IndexError("pop from empty list")
    
    if not a:
        # No argument provided, pop from the last list
        if not self.lists[-1]:
            # If the last list is empty, find the last non-empty list
            for i in range(len(self.lists) - 1, -1, -1):
                if self.lists[i]:
                    return self.lists[i].pop()
            raise IndexError("pop from empty list")
        return self.lists[-1].pop()
    else:
        # Argument provided, use it as index
        index = a[0]
        if index < 0:
            index += len(self)
        
        list_idx, rel_idx = self._translate_index(index)
        if list_idx is None:
            raise IndexError("pop index out of range")
        
        item = self.lists[list_idx].pop(rel_idx)
        
        # If the list becomes empty after popping, remove it
        if not self.lists[list_idx]:
            del self.lists[list_idx]
            
        return item
