def tuple_for_index(self, index):
    """
    Returns information about a block at a given integer index.
    
    Args:
        index (int): The index of the block to retrieve
        
    Returns:
        tuple: A tuple containing (block_hash, parent_hash, weight)
    """
    # Check if index is within locked chain range
    if index < len(self._locked_chain):
        block_hash, parent_hash, weight = self._locked_chain[index]
        return (block_hash, parent_hash, weight)
    
    # If index is beyond locked chain, it's in the unlocked chain
    # Calculate the actual index in the unlocked chain
    unlocked_index = index - len(self._locked_chain)
    
    # Get the longest local block chain
    longest_chain = self._longest_local_block_chain()
    
    if unlocked_index < len(longest_chain):
        block_hash, parent_hash, weight = longest_chain[unlocked_index]
        return (block_hash, parent_hash, weight)
    
    # Index out of range
    raise IndexError("Block index %d is out of range" % index)
