def pop(self, index=None):
    """Remove and return an item at a specified index.

    If no index is specified, remove and return the last item.

    If the index is not the last position, replace the item at that index 
    in the internal list with a placeholder, remove the item from the 
    internal mapping, and mark the index as dead.

    Args:
        index (int, optional): The index of the item to remove. 
            If None, removes the last item. Defaults to None.

    Returns:
        The removed item.

    Raises:
        IndexError: If the index is out of range.
    """
    if not self.item_index_map:
        raise IndexError('pop from empty IndexedSet')

    if index is None:
        # Pop the last item
        index = len(self) - 1

    # Convert negative indices to positive
    if index < 0:
        index += len(self)

    # Check bounds
    if index < 0 or index >= len(self):
        raise IndexError('IndexedSet index out of range')

    # Get the real index in item_list
    real_index = self._get_real_index(index)

    # Get the item to return
    item = self.item_list[real_index]

    # Remove from the set (this will mark it as dead)
    self.remove(item)

    return item
