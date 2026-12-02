def make_grouping_by_index(schema, flat_values):
    """
    Create a grouping from a schema by filling it with values from a flat list.

    :param schema: A grouping value that defines the structure to be filled
    :param flat_values: A flat list of scalar values to fill the schema with
    :return: A grouping with the same structure as the schema, filled with values
    """
    # Flatten the schema to determine how many values we need
    flattened_schema = flatten_grouping(schema)

    # Check if we have enough values
    if len(flat_values) < len(flattened_schema):
        raise ValueError("Not enough values in flat_values to fill the schema")

    # Recursively build the grouping by filling the schema with values
    def _build_grouping(schema, values_iter):
        if isinstance(schema, (tuple, list)):
            return type(schema)(_build_grouping(s, values_iter) for s in schema)
        elif isinstance(schema, dict):
            return AttributeDict({k: _build_grouping(v, values_iter) for k, v in schema.items()})
        else:
            # This is a scalar value in the schema, so we take the next value from our iterator
            return next(values_iter)

    # Create an iterator over flat_values to consume values one by one
    values_iter = iter(flat_values)
    return _build_grouping(schema, values_iter)
