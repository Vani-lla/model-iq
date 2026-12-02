def make_grouping_by_index(schema, flat_values):
    """
    Create a grouping from a schema by filling it with values from a flat list.

    :param schema: A grouping value that defines the structure to be filled
    :param flat_values: A flat list of scalar values to fill the schema with
    :return: A grouping with the same structure as the schema, filled with values
    """
    # Validate that flat_values is a list
    if not isinstance(flat_values, list):
        raise ValueError("flat_values must be a list")

    def _perform_make_grouping_like(value, next_values):
        if isinstance(value, (tuple, list)):
            return type(value)(
                _perform_make_grouping_like(el, next_values)
                for el in value
            )

        if isinstance(value, dict):
            return AttributeDict({
                k: _perform_make_grouping_like(v, next_values)
                for k, v in value.items()
            })

        return next_values.pop(0)

    return _perform_make_grouping_like(schema, list(flat_values))
