def remove(self, name):
    self.names.remove(name)
    del self.name2val[name]
    
    # Remove all dependencies after 'name'
    if name in self.name2after:
        for dependent in list(self.name2after[name]):
            if dependent in self.name2before:
                self.name2before[dependent].discard(name)
        del self.name2after[name]
    
    # Remove all dependencies before 'name'
    if name in self.name2before:
        for dependent in list(self.name2before[name]):
            if dependent in self.name2after:
                self.name2after[dependent].discard(name)
        del self.name2before[name]
    
    # Remove from required sets
    self.req_after.discard(name)
    self.req_before.discard(name)
    
    # Remove all edges involving 'name' from order
    self.order = [(u, v) for u, v in self.order if u != name and v != name]
