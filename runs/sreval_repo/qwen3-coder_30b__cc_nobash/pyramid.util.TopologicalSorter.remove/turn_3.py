def remove(self, name):
    self.names.remove(name)
    del self.name2val[name]
