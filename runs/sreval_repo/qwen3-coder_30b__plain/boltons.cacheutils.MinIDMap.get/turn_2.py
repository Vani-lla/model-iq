def get(self, a):
    try:
        return self.mapping[a][0]  # if object is mapped, return ID
    except KeyError:
        pass

    # Find the smallest available non-negative integer ID
    if not hasattr(self, '_next_id'):
        self._next_id = 0
    
    # If we have free IDs from previously deleted entries, use those first
    if self.free:
        nxt = self.free.pop(0)
    else:
        # Otherwise, find the smallest missing non-negative integer
        # Start from 0 and look for the first gap
        nxt = 0
        while nxt in self.ref_map:
            nxt += 1
    
    # Always use the next highest ID, never reuse any ID
    ref = weakref.ref(a, self._clean)
    self.mapping[a] = (nxt, ref)
    self.ref_map[ref] = nxt
    return nxt
