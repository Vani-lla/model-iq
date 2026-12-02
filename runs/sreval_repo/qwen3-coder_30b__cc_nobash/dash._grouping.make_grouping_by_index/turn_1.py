def make_grouping_by_index(schema, flat_values):
    """
    Create a grouping from a schema by filling it with values from a flat list.

    :param schema: A grouping value that defines the structure to be filled
    :param flat_values: A list of scalar values to fill the schema with
    :return: A grouping value with the same structure as schema, but filled with values
        from flat_values
    """
    # Flatten the schema to get the expected structure
    flattened_schema = flatten_grouping(schema)

    # Check that we have enough values to fill the schema
    if len(flat_values) != len(flattened_schema):
        raise ValueError(
            f"Length mismatch: expected {len(flattened_schema)} values, got {len(flat_values)}"
        )

    # Create a generator to iterate through flat_values
    value_iter = iter(flat_values)

    def _make_grouping_recursive(schema_element):
        if isinstance(schema_element, (tuple, list)):
            return type(schema_element)(_make_grouping_recursive(el) for el in schema_element)
        elif isinstance(schema_element, dict):
            return AttributeDict({k: _make_grouping_recursive(v) for k, v in schema_element.items()})
        else:
            # This is a scalar value in the schema, so we use the next value from flat_values
            return next(value_iter)

    return _make_grouping_recursive(schema)
