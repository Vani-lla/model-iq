def remove(self, name):
    if name not in self.names:
        return

    self.names.remove(name)
    del self.name2val[name]

    # Remove from before/after dependencies
    if name in self.name2before:
        del self.name2before[name]
    if name in self.name2after:
        del self.name2after[name]

    # Remove any references to this node in the order list
    self.order = [(a, b) for a, b in self.order if a != name and b != name]

    # Remove from required dependencies
    if name in self.req_before:
        self.req_before.remove(name)
    if name in self.req_after:
        self.req_after.remove(name)
