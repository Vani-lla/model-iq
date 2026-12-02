def tuple_for_index(self, index):
    if index < 0:
        # Handle negative indices (counting from end)
        index = self.length() + index

    # Check if index is within bounds
    if index >= self.length() or index < 0:
        return None

    # If index is in locked chain
    if index < len(self._locked_chain):
        return self._locked_chain[index]

    # If index is in unlocked chain, we need to get it from the longest chain
    unlocked_index = index - len(self._locked_chain)
    longest_chain = self._longest_local_block_chain()
    if unlocked_index >= len(longest_chain):
        return None

    # Get the hash from the longest chain (remember longest_chain is reversed)
    # Index 0 in tuple_for_index should map to last element of longest_chain
    # Index 1 in tuple_for_index should map to second-to-last element, etc.
    chain_index = -unlocked_index - 1
    the_hash = longest_chain[chain_index]
    parent_hash = self.parent_hash if unlocked_index <= 0 else longest_chain[chain_index + 1]
    weight = self.weight_lookup.get(the_hash)

    return (the_hash, parent_hash, weight)
