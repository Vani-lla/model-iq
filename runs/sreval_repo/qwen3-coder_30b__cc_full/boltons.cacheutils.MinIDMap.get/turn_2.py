def get(self, a):
    try:
        return self.mapping[a][0]  # if object is mapped, return ID
    except KeyError:
        pass

    # Always use the next highest ID, never reuse any ID
    if not hasattr(self, '_next_id'):
        self._next_id = 0
    nxt = self._next_id
    self._next_id += 1

    ref = weakref.ref(a, self._clean)
    self.mapping[a] = (nxt, ref)
    self.ref_map[ref] = nxt
    return nxt
