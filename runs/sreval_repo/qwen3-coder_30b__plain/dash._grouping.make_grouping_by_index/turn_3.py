def make_grouping_by_index(schema, flat_values):
    if not isinstance(flat_values, list):
        raise ValueError(
            "The flat_values argument must be a list. "
            f"Received value of type {type(flat_values)}"
        )
    
    # Calculate the expected number of leaf values from the schema
    expected_length = grouping_len(schema)
    
    # Check if the number of flat values matches the expected length
    if len(flat_values) != expected_length:
        raise ValueError(
            f"The number of flat values ({len(flat_values)}) does not match "
            f"the expected number of leaves required by the schema ({expected_length})."
        )
    
    def _perform_make_grouping_like(value, next_values):
        if isinstance(value, (tuple, list)):
            return list(
                _perform_make_grouping_like(el, next_values)
                for i, el in enumerate(value)
            )

        if isinstance(value, dict):
            return {
                k: _perform_make_grouping_like(v, next_values)
                for i, (k, v) in enumerate(value.items())
            }

        return next_values.pop(0)

    return _perform_make_grouping_like(schema, list(flat_values))
