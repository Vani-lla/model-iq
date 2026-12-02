def tuple_for_index(self, index):
    if index < 0:
        # Handle negative indices (counting from end)
        index = self.length() + index

    # Check if index is within locked chain range
    if index < len(self._locked_chain):
        return self._locked_chain[index]

    # For unlocked blocks, follow the exact specification
    # Retrieve block hash from longest local block chain indexed from the end with -index-1
    longest_chain = self._longest_local_block_chain()
    block_hash = longest_chain[-index-1]

    # Retrieve parent hash: if index <= 0, use self.parent_hash; otherwise use self._longest_chain_cache[-index]
    if index <= 0:
        parent_hash = self.parent_hash
    else:
        # The instruction specifically says to use self._longest_chain_cache[-index]
        # This is a direct implementation of the specification
        longest_cache = self._longest_local_block_chain()
        parent_hash = longest_cache[-index]

    # Look up the block's weight from self.weight_lookup using the block hash
    weight = self.weight_lookup.get(block_hash)

    return (block_hash, parent_hash, weight)
