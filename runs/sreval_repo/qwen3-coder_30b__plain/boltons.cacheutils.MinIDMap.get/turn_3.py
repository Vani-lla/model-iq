def get(self, a):
    try:
        # Check if object is already mapped
        id_ref = self.mapping[a]
        return id_ref[0]  # return ID
    except KeyError:
        pass

    if self.free:  # if there are any free IDs, use the smallest
        nxt = heapq.heappop(self.free)
    else:  # if there are no free numbers, use the next highest ID
        nxt = len(self.mapping)
    
    # Create weak reference - this allows objects to be garbage collected
    def cleanup_callback(ref):
        # When object is garbage collected, remove from ref_map
        for obj, (obj_id, obj_ref) in list(self.mapping.items()):
            if obj_ref is ref:
                del self.mapping[obj]
                heapq.heappush(self.free, obj_id)
                break
    
    ref = weakref.ref(a, cleanup_callback)
    self.mapping[a] = (nxt, ref)
    self.ref_map[nxt] = ref
    return nxt
