def add(self, name, val, after=None, before=None):
    """Add a node to the topological sorter with a specified name and value.

    :param name: The name of the node to add
    :param val: The value associated with the node
    :param after: Node(s) that this node should come after
    :param before: Node(s) that this node should come before
    """
    # If a node with this name already exists, remove it first
    if name in self.names:
        self.remove(name)

    # Add the node name to our list
    self.names.append(name)

    # Store the value for this node
    self.name2val[name] = val

    # Handle 'after' constraints - can be single item or sequence
    if after is not None:
        if not is_nonstr_iter(after):
            after = (after,)
        self.name2after[name] = after
        self.req_after.add(name)
        for a in after:
            # Handle sentinel values FIRST and LAST specially
            if a is FIRST:
                # Node should come immediately after FIRST sentinel
                self.order.append((self.first, name))
            elif a is LAST:
                # Node should come before LAST sentinel (but this would be handled by default ordering)
                pass
            else:
                self.order.append((a, name))

    # Handle 'before' constraints - can be single item or sequence  
    if before is not None:
        if not is_nonstr_iter(before):
            before = (before,)
        self.name2before[name] = before
        self.req_before.add(name)
        for b in before:
            # Handle sentinel values FIRST and LAST specially
            if b is FIRST:
                # Node should come before FIRST sentinel (but this would be handled by default ordering)
                pass
            elif b is LAST:
                # Node should come immediately before LAST sentinel
                self.order.append((name, self.last))
            else:
                self.order.append((name, b))

    # Handle default 'after' constraints
    if after is None and self.default_after is not None:
        default_after = self.default_after
        if not is_nonstr_iter(default_after):
            default_after = (default_after,)
        self.name2after[name] = default_after
        self.req_after.add(name)
        for a in default_after:
            # Handle sentinel values FIRST and LAST specially
            if a is FIRST:
                self.order.append((self.first, name))
            elif a is LAST:
                pass  # Handled by default ordering
            else:
                self.order.append((a, name))

    # Handle default 'before' constraints  
    if before is None and self.default_before is not None:
        default_before = self.default_before
        if not is_nonstr_iter(default_before):
            default_before = (default_before,)
        self.name2before[name] = default_before
        self.req_before.add(name)
        for b in default_before:
            # Handle sentinel values FIRST and LAST specially
            if b is FIRST:
                pass  # Handled by default ordering
            elif b is LAST:
                self.order.append((name, self.last))
            else:
                self.order.append((name, b))
