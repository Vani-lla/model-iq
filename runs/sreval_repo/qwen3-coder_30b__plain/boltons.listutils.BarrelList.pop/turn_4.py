def pop(self, *a):
    lists = self.lists
    if not a:
        # No index specified, pop from last list
        if not lists:
            raise IndexError("pop from empty list")
        popped = lists[-1].pop()
        # Remove the list if it's now empty and there's more than one list
        if not lists[-1] and len(lists) > 1:
            del lists[-1]
        return popped
    
    index = a[0]
    if index is None:
        # None index treated same as no index
        if not lists:
            raise IndexError("pop from empty list")
        return lists[-1].pop()
    
    # Handle negative indices by converting to positive
    if index < 0:
        index += len(self)
    
    # For any other index, try to translate and pop
    try:
        list_idx, rel_idx = self._translate_index(index)
        if list_idx is not None:
            if not lists:
                raise IndexError("pop from empty list")
            popped = lists[list_idx].pop(rel_idx)
            # Remove the list if it's now empty and there's more than one list
            if not lists[list_idx] and len(lists) > 1:
                del lists[list_idx]
            return popped
        else:
            # Invalid index - raise IndexError as per Python list behavior
            raise IndexError("pop index out of range")
    except IndexError:
        # Re-raise IndexError as expected
        raise
    except:
        # For any other exception, raise IndexError (as per Python list behavior)
        raise IndexError("pop index out of range")
