def make_grouping_by_index(schema, flat_values):
    """
    Create a grouping structure by filling a provided schema with values from a flat list.

    :param schema: A grouping value representing the expected structure
    :param flat_values: A list of scalar values to fill the schema with
    :return: grouping value with the same structure as schema, filled with values from flat_values
    """
    if isinstance(schema, (tuple, list)):
        result = []
        for schema_el in schema:
            if isinstance(schema_el, (dict, tuple, list)):
                # Recursively process nested structures
                result.append(make_grouping_by_index(schema_el, flat_values))
            else:
                # This is a scalar value in the schema, so we take the next value from flat_values
                if flat_values:
                    result.append(flat_values.pop(0))
                else:
                    raise ValueError("Not enough values in flat_values to fill the schema")
        return tuple(result) if isinstance(schema, tuple) else result
    
    if isinstance(schema, dict):
        result = {}
        for key, schema_el in schema.items():
            if isinstance(schema_el, (dict, tuple, list)):
                # Recursively process nested structures
                result[key] = make_grouping_by_index(schema_el, flat_values)
            else:
                # This is a scalar value in the schema, so we take the next value from flat_values
                if flat_values:
                    result[key] = flat_values.pop(0)
                else:
                    raise ValueError("Not enough values in flat_values to fill the schema")
        return result
    
    # If schema is a scalar value, return the first available value from flat_values
    if flat_values:
        return flat_values.pop(0)
    else:
        raise ValueError("Not enough values in flat_values to fill the schema")
