def pop(self, index=None):
    """Remove and return an item from the IndexedSet at a specified index.
    
    If no index is specified, remove and return the last item.
    
    Args:
        index (int, optional): The index of the item to remove and return.
                              If None, removes and returns the last item.
    
    Returns:
        The item that was removed from the set.
    
    Raises:
        IndexError: If the IndexedSet is empty or the index is out of range.
    """
    if not self.item_index_map:
        raise IndexError('pop from empty IndexedSet')
    
    if index is None:
        # Remove and return the last item
        while True:
            try:
                item = self.item_list.pop()
                if item is not _MISSING:
                    break
            except IndexError:
                raise IndexError('pop from empty IndexedSet')
        didx = self.item_index_map.pop(item)
        self._add_dead(didx)
        self._cull()
        return item
    else:
        # Remove and return the item at the specified index
        index = operator.index(index)
        if index < 0:
            index += len(self)
        
        real_index = self._get_real_index(index)
        try:
            item = self.item_list[real_index]
        except IndexError:
            raise IndexError('IndexedSet index out of range')
        
        if item is _MISSING:
            raise IndexError('IndexedSet index out of range')
            
        didx = self.item_index_map.pop(item)
        self.item_list[real_index] = _MISSING
        self._add_dead(didx)
        self._cull()
        return item
