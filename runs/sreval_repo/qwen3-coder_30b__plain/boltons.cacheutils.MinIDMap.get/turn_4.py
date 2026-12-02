def get(self, a):
    try:
        # Check if object is already mapped
        return self.mapping[a][0]  # return ID if object is mapped
    except KeyError:
        pass

    # Check if there are any recycled IDs available
    if self.free:
        # Reuse an existing ID
        new_id = self.free.pop()
        # Create weak reference and map it to the new ID
        ref = weakref.ref(a, self._on_object_garbage_collected)
        self.mapping[a] = [new_id, ref]
        self.ref_map[new_id] = ref
        return new_id

    # No recycled IDs available, assign a new one
    new_id = len(self.ref_map) + 1
    ref = weakref.ref(a, self._on_object_garbage_collected)
    self.mapping[a] = [new_id, ref]
    self.ref_map[new_id] = ref
    return new_id

def _on_object_garbage_collected(self, ref):
    """Callback when an object is garbage collected"""
    # Find which object this reference corresponds to
    for obj, (obj_id, obj_ref) in self.mapping.items():
        if obj_ref is ref:
            # Remove the mapping and add ID to free list
            del self.mapping[obj]
            self.free.append(obj_id)
            # Remove from ref_map as well
            del self.ref_map[obj_id]
            break
