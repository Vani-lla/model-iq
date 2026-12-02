def update(self, iterable):
    if type(iterable) is type(self):
        # ManyToMany merging is not implemented - do nothing
        return
    elif callable(getattr(iterable, 'keys', None)):
        # Handle dictionary-like objects
        for k in iterable.keys():
            self.add(k, iterable[k])
    else:
        # Handle list of tuples
        for k, v in iterable:
            self.add(k, v)
