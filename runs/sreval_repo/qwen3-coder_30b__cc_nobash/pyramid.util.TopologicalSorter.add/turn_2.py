def add(self, name, val, after=None, before=None):
    """Add a node to the topological sorter with a specified name and value.

    :param name: The name of the node to add
    :param val: The value associated with the node
    :param after: Node(s) that this node should come after
    :param before: Node(s) that this node should come before
    """
    # Add the node name to our list
    self.names.append(name)

    # Store the value for this node
    self.name2val[name] = val

    # Handle 'after' constraints
    if after is not None:
        if not isinstance(after, (list, tuple)):
            after = [after]
        self.name2after[name] = after
        self.req_after.add(name)
        for a in after:
            self.order.append((a, name))

    # Handle 'before' constraints
    if before is not None:
        if not isinstance(before, (list, tuple)):
            before = [before]
        self.name2before[name] = before
        self.req_before.add(name)
        for b in before:
            self.order.append((name, b))

    # Handle default 'after' constraints
    if after is None and self.default_after is not None:
        default_after = self.default_after
        if not isinstance(default_after, (list, tuple)):
            default_after = [default_after]
        self.name2after[name] = default_after
        self.req_after.add(name)
        for a in default_after:
            self.order.append((a, name))

    # Handle default 'before' constraints  
    if before is None and self.default_before is not None:
        default_before = self.default_before
        if not isinstance(default_before, (list, tuple)):
            default_before = [default_before]
        self.name2before[name] = default_before
        self.req_before.add(name)
        for b in default_before:
            self.order.append((name, b))
