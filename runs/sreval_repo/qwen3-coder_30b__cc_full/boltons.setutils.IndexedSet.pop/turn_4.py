def pop(self, index=None):
    """Remove and return an item from the IndexedSet at a specified index.

    Args:
        index (int, optional): The index of the item to remove. If None,
            removes and returns the last item. Defaults to None.

    Returns:
        The removed item.

    Raises:
        IndexError: If the index is out of range.
    """
    if not self.item_index_map:
        raise IndexError('pop from empty IndexedSet')

    if index is None:
        # Remove and return the last item
        index = len(self) - 1

    # Handle negative indexing
    if index < 0:
        index += len(self)

    # Get the real index in the underlying list
    real_index = self._get_real_index(index)

    try:
        item = self.item_list[real_index]
    except IndexError:
        raise IndexError('IndexedSet index out of range')

    # Check if item exists at that position
    if item is _MISSING:
        raise IndexError('IndexedSet index out of range')

    # Remove the item from the set
    self.remove(item)
    return item
