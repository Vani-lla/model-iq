def remove(self, name):
    """Remove a node identified by 'name' from the internal data structures."""
    if name not in self.name2val:
        return
    
    # Remove from names list
    if name in self.names:
        self.names.remove(name)
    
    # Remove from order
    if name in self.order:
        self.order.remove(name)
    
    # Remove from name2val
    del self.name2val[name]
    
    # Remove from before/after relationships
    if name in self.name2before:
        del self.name2before[name]
    
    if name in self.name2after:
        del self.name2after[name]
    
    # Remove from req_before and req_after sets
    self.req_before.discard(name)
    self.req_after.discard(name)
