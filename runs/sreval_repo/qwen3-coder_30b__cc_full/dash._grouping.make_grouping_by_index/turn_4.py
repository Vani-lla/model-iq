def make_grouping_by_index(schema, flat_values):
    """
    Create a grouping from a schema by filling it with values from a flat list.

    :param schema: A grouping value that defines the structure to be filled
    :param flat_values: A flat list of scalar values to fill the schema with
    :return: A grouping with the same structure as the schema, filled with values
    """
    # Validate that flat_values is a list
    if not isinstance(flat_values, list):
        raise ValueError(
            "The flat_values argument must be a list. "
            f"Received value of type {type(flat_values)}"
        )

    expected_length = len(flatten_grouping(schema))
    if len(flat_values) != expected_length:
        raise ValueError(
            f"The specified grouping pattern requires {expected_length} "
            f"elements but received {len(flat_values)}\n"
            f"    Grouping pattern: {repr(schema)}\n"
            f"    Values: {flat_values}"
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
