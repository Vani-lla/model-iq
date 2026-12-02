def get(self, a):
    try:
        return self.mapping[a][0]  # if object is mapped, return ID
    except KeyError:
        pass

    # Since we cannot assign new IDs or recycle them, we should not create new mappings
    # Just use weak reference without ID assignment
    ref = weakref.ref(a)
    # Don't assign any ID or add to mapping since ID assignment is prohibited
    raise KeyError("Object not found and ID assignment is prohibited")
