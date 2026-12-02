def add(self, name, val, after=None, before=None):
    """Add a node to the topological sorter with a specified name and value."""
    if name in self.names:
        self.remove(name)
    self.names.append(name)
    self.name2val[name] = val

    # Handle before dependencies
    if before is not None:
        if not is_nonstr_iter(before):
            before = (before,)
        for b in before:
            self.req_before.add(name)
            self.name2before.setdefault(name, []).append(b)
            self.order.append((b, name))

    # Handle after dependencies
    if after is not None:
        if not is_nonstr_iter(after):
            after = (after,)
        for a in after:
            self.req_after.add(name)
            self.name2after.setdefault(name, []).append(a)
            self.order.append((name, a))

    # Handle default dependencies
    if before is None and self.default_before is not LAST:
        self.req_before.add(name)
        self.name2before.setdefault(name, []).append(self.default_before)
        self.order.append((self.default_before, name))

    if after is None and self.default_after is not None:
        self.req_after.add(name)
        self.name2after.setdefault(name, []).append(self.default_after)
        self.order.append((name, self.default_after))
