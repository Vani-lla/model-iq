def tuple_for_index(self, index):
    if index < 0:
        index = self.length() + index
    size = len(self._locked_chain)
    if 0 <= index < size:
        return self._locked_chain[index]
    
    # Handle unlocked blocks
    longest_chain = self._longest_local_block_chain()
    if index >= size:
        # Retrieve block hash from longest local block chain indexed from the end
        block_hash = longest_chain[-index-1]
        
        # Retrieve parent hash
        if index <= 0:
            parent_hash = self.parent_hash
        else:
            parent_hash = self._longest_chain_cache[-index]
        
        # Look up weight
        weight = self.weight_lookup[block_hash]
        
        return (block_hash, parent_hash, weight)
    
    raise NotImplementedError()
