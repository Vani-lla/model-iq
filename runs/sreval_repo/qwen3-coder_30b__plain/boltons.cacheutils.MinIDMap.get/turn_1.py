def get(self, a):
    """Retrieve the ID associated with a given object, assigning a new ID if the object is not yet mapped."""
    try:
        return self.mapping[a]
    except KeyError:
        # Object not yet mapped, assign new ID
        if self.free:
            # Reuse an existing free ID
            id = self.free.pop()
        else:
            # Assign new ID (largest existing ID + 1)
            id = len(self.mapping) + 1
            
        self.mapping[a] = id
        self.ref_map[id] = a
        return id
