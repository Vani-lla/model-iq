def tuple_for_index(self, index):
    if index < 0:
        index = self.length() + index
    # Only negative index adjustment is implemented in this round.
    # The rest of the logic is not implemented yet.
    
    if index < len(self._locked_chain):
        return self._locked_chain[index]
    
    raise NotImplementedError()
