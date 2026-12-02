def tuple_for_index(self, index):
    if index < 0:
        # Handle negative indices (counting from end)
        index = self.length() + index

    # Check if index is within locked chain range
    if index < len(self._locked_chain):
        return self._locked_chain[index]

    # For unlocked blocks, we need to get the appropriate block
    # Calculate offset into unlocked chain
    unlocked_index = index - len(self._locked_chain)
    longest_chain = self._longest_local_block_chain()

    if unlocked_index < 0 or unlocked_index >= len(longest_chain):
        raise IndexError("Block index out of range")

    # Get the hash from the longest chain
    the_hash = longest_chain[unlocked_index]
    weight = self.weight_lookup.get(the_hash)

    # For parent hash, we need to look up the previous block in the chain
    if unlocked_index == 0:
        parent_hash = self.parent_hash
    else:
        parent_hash = longest_chain[unlocked_index-1]

    return (the_hash, parent_hash, weight)
