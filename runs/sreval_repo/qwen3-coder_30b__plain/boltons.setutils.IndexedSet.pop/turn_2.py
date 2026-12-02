def pop(self, index=None):
    if index is None:
        # Pop from the end if no index provided
        if not self.item_index_map:
            raise KeyError('pop from empty IndexedSet')
        # Get the last item by iterating through the list
        for i in range(len(self.item_list) - 1, -1, -1):
            if self.item_list[i] is not _MISSING:
                item = self.item_list[i]
                self.item_list[i] = _MISSING
                del self.item_index_map[item]
                self._add_dead(i)
                return item
    
    # Handle negative indices
    if index == -1 or (index >= 0 and index == len(self) - 1):
        # Pop from the end
        if not self.item_index_map:
            raise KeyError('pop from empty IndexedSet')
        # Get the last item by iterating through the list
        for i in range(len(self.item_list) - 1, -1, -1):
            if self.item_list[i] is not _MISSING:
                item = self.item_list[i]
                self.item_list[i] = _MISSING
                del self.item_index_map[item]
                self._add_dead(i)
                return item
    
    # Handle specific index (not the last position)
    real_index = self._get_real_index(index)
    try:
        ret = self.item_list[real_index]
        if ret is _MISSING:
            raise KeyError('pop index out of range')
    except IndexError:
        raise KeyError('pop index out of range')
    
    self.item_list[real_index] = _MISSING
    del self.item_index_map[ret]
    self._add_dead(real_index)
    return ret
