def update(self, iterable):
    if type(iterable) is type(self):
        other = iterable
        for k in other.data:
            if k not in self.data:
                self.data[k] = other.data[k]
            else:
                self.data[k].update(other.data[k])
        for k in other.inv.data:
            if k not in self.inv.data:
                self.inv.data[k] = other.inv.data[k]
            else:
                self.inv.data[k].update(other.inv.data[k])
    elif hasattr(iterable, 'keys'):
        # Handle dictionary-like objects
        for k in iterable.keys():
            self.add(k, iterable[k])
    return
