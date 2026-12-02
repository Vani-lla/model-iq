def get(self, a):
    try:
        return self.mapping[a][0]  # if object is mapped, return ID
    except KeyError:
        pass

    if self.free:  # if there are any free IDs, use the smallest
        nxt = heapq.heappop(self.free)
    else:  # if there are no free numbers, use the next highest ID
        nxt = len(self.mapping)

    # Use weak reference but without cleanup callback to prevent automatic recycling
    ref = weakref.ref(a)
    self.mapping[a] = (nxt, ref)
    self.ref_map[ref] = nxt
    return nxt
