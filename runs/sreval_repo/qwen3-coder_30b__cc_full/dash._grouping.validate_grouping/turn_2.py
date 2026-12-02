def validate_grouping(grouping, schema, full_schema=None, path=()):
    """
    Validate if a given grouping matches a specified schema.

    :param grouping: The grouping value to validate
    :param schema: The schema to validate against
    :param full_schema: The full schema for error messages (optional)
    :param path: Current path in the schema for error messages (optional)
    """
    if full_schema is None:
        full_schema = schema

    # If schema is a list or tuple, grouping must also be a list or tuple
    if isinstance(schema, (list, tuple)):
        SchemaTypeValidationError.check(grouping, full_schema, path, (list, tuple))
        SchemaLengthValidationError.check(grouping, full_schema, path, len(schema))
        for i, (group_el, schema_el) in enumerate(zip(grouping, schema)):
            validate_grouping(group_el, schema_el, full_schema, path + (i,))
    # If schema is a dict, grouping must also be a dict
    elif isinstance(schema, dict):
        SchemaTypeValidationError.check(grouping, full_schema, path, dict)
        SchemaKeysValidationError.check(grouping, full_schema, path, schema.keys())
        for k, schema_el in schema.items():
            validate_grouping(grouping[k], schema_el, full_schema, path + (k,))
    # For scalar values, just check that types match
    else:
        SchemaTypeValidationError.check(grouping, full_schema, path, type(schema))
