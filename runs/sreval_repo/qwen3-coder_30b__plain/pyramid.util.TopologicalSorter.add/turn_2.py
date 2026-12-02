def add(self, name, val, after=None, before=None):
    """Add a node to the topological sorter with a specified name and value.

    :param name: The name of the node to add.
    :param val: The value associated with the node.
    :param after: A name or list of names that this node should come after.
    :param before: A name or list of names that this node should come before.
    """
    if name in self.names:
        raise ValueError("Node %s already exists" % name)
    
    self.names.append(name)
    self.name2val[name] = val
    
    # Handle 'before' dependencies
    if before is not None:
        before = as_sorted_tuple(before)
        self.name2before[name] = before
        for other in before:
            if other not in self.names:
                raise ValueError("Unknown node %s in before clause" % other)
            self.order.append((name, other))
        self.req_before.add(name)
    else:
        before = ()
        self.name2before[name] = before
    
    # Handle 'after' dependencies
    if after is not None:
        after = as_sorted_tuple(after)
        self.name2after[name] = after
        for other in after:
            if other not in self.names:
                raise ValueError("Unknown node %s in after clause" % other)
            self.order.append((other, name))
        self.req_after.add(name)
    else:
        after = ()
        self.name2after[name] = after
    
    # Handle default ordering
    if self.default_before is not LAST and name not in self.req_before:
        if self.default_before is FIRST:
            self.order.append((self.first, name))
        else:
            self.order.append((name, self.default_before))
    
    if self.default_after is not None and name not in self.req_after:
        if self.default_after is LAST:
            self.order.append((name, self.last))
        else:
            self.order.append((self.default_after, name))
