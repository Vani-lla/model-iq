def make_grouping_by_index(schema, flat_values):
    if not isinstance(flat_values, list):
        raise ValueError(
            "The flat_values argument must be a list. "
            f"Received value of type {type(flat_values)}"
        )

    # Count the number of leaves in the schema
    def _count_leaves(value):
        if isinstance(value, (tuple, list)):
            return sum(_count_leaves(el) for el in value)
        elif isinstance(value, dict):
            return sum(_count_leaves(v) for v in value.values())
        else:
            return 1

    expected_count = _count_leaves(schema)

    if len(flat_values) != expected_count:
        raise ValueError(
            f"The number of values in flat_values ({len(flat_values)}) "
            f"does not match the number of leaves required by the schema ({expected_count})"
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
