def tuple_for_index(self, index):
    # Handle negative indexing by converting to positive index
    if index < 0:
        index = self.length() + index
    
    # Check if index is valid
    if index < 0 or index >= self.length():
        raise IndexError("Block index out of range")
    
    size = len(self._locked_chain)
    if index < size:
        return self._locked_chain[index]
    index -= size

    longest_chain = self._longest_local_block_chain()
    the_hash = longest_chain[-index-1]
    parent_hash = self.parent_hash if index <= 0 else self._longest_chain_cache[-index]
    weight = self.weight_lookup.get(the_hash)
    return (the_hash, parent_hash, weight)
