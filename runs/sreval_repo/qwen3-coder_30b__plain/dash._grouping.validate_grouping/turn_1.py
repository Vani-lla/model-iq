def validate_grouping(grouping, schema, full_schema=None, path=()):
    """
    Validate if a given grouping matches a specified schema.

    :param grouping: The grouping value to validate
    :param schema: The schema to validate against
    :param full_schema: The complete schema for error messages (optional)
    :param path: The current path in the schema for error messages (optional)
    :raises SchemaTypeValidationError: If the grouping doesn't match the schema type
    :raises SchemaLengthValidationError: If the grouping doesn't match the schema length
    :raises SchemaKeysValidationError: If the grouping doesn't match the schema keys
    """
    if full_schema is None:
        full_schema = schema

    # Validate type matching
    if isinstance(schema, (tuple, list)):
        SchemaTypeValidationError.check(grouping, full_schema, path, (tuple, list))
        SchemaLengthValidationError.check(grouping, full_schema, path, len(schema))
        for i, (group_el, schema_el) in enumerate(zip(grouping, schema)):
            validate_grouping(group_el, schema_el, full_schema, path + (i,))
    elif isinstance(schema, dict):
        SchemaTypeValidationError.check(grouping, full_schema, path, dict)
        SchemaKeysValidationError.check(grouping, full_schema, path, schema.keys())
        for k, schema_el in schema.items():
            validate_grouping(grouping[k], schema_el, full_schema, path + (k,))
    else:
        # For scalar values, no validation needed beyond type checking
        pass
