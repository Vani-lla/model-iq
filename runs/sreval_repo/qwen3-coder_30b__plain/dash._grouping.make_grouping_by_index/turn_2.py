def make_grouping_by_index(schema, flat_values):
    if not isinstance(flat_values, list):
        raise ValueError("flat_values must be of type list")
    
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
