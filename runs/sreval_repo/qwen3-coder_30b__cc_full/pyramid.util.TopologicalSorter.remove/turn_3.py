def remove(self, name):
    if name not in self.names:
        return

    self.names.remove(name)
    del self.name2val[name]

    # Remove dependencies from name2after and name2before
    after = self.name2after.pop(name, [])
    if after:
        self.req_after.remove(name)
        for u in after:
            self.order.remove((u, name))

    before = self.name2before.pop(name, [])
    if before:
        self.req_before.remove(name)
        for u in before:
            self.order.remove((name, u))

    # Clean up any dependencies that reference the removed node
    for dep_name, deps in list(self.name2before.items()):
        # Filter out references to the removed node
        new_deps = tuple(dep for dep in deps if dep != name)
        if len(new_deps) < len(deps):
            self.name2before[dep_name] = new_deps

    for dep_name, deps in list(self.name2after.items()):
        # Filter out references to the removed node
        new_deps = tuple(dep for dep in deps if dep != name)
        if len(new_deps) < len(deps):
            self.name2after[dep_name] = new_deps
