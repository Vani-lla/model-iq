def remove(self, name):
    if name not in self.names:
        return

    self.names.remove(name)
    del self.name2val[name]

    # Remove from before dependencies
    if name in self.name2before:
        del self.name2before[name]

    # Remove from after dependencies  
    if name in self.name2after:
        del self.name2after[name]

    # Remove any references to this node in the order list
    self.order = [(a, b) for a, b in self.order if a != name and b != name]

    # Remove from requirement sets
    if name in self.req_before:
        self.req_before.remove(name)
    if name in self.req_after:
        self.req_after.remove(name)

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
