def remove(self, name):
    try:
        self.names.remove(name)
    except ValueError:
        # Name not in list, nothing to do
        return
    
    del self.name2val[name]
    
    # Remove after dependencies
    after = self.name2after.pop(name, [])
    if after:
        self.req_after.discard(name)
        for u in after:
            try:
                self.order.remove((u, name))
            except ValueError:
                pass  # Relationship not found, continue
    
    # Remove before dependencies  
    before = self.name2before.pop(name, [])
    if before:
        self.req_before.discard(name)
        for u in before:
            try:
                self.order.remove((name, u))
            except ValueError:
                pass  # Relationship not found, continue
