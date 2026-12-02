def add(self, name, val, after=None, before=None):
    # Remove existing node if it exists (this handles replacement)
    if name in self.names:
        self.remove(name)
    
    # Add new node
    self.names.append(name)
    self.name2val[name] = val
    
    # Set constraints
    if after is None and before is None:
        before = self.default_before
        after = self.default_after
    
    if after is not None:
        if not is_nonstr_iter(after):
            after = (after,)
        self.name2after[name] = after
        self.order += [(u, name) for u in after]
        self.req_after.add(name)
    
    if before is not None:
        if not is_nonstr_iter(before):
            before = (before,)
        self.name2before[name] = before
        self.order += [(name, o) for o in before]
        self.req_before.add(name)
