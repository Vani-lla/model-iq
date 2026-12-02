def tuple_for_index(self, index):
    if index < 0:
        index = self.length() + index
    size = len(self._locked_chain)
    if 0 <= index < size:
        return self._locked_chain[index]
    raise NotImplementedError()
