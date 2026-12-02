def validate_grouping(grouping, schema, full_schema=None, path=()):
    if full_schema is None:
        full_schema = schema

    if isinstance(schema, (tuple, list)):
        SchemaTypeValidationError.check(grouping, full_schema, path, (tuple, list))

        # Only validate elements that exist in both grouping and schema
        min_len = min(len(grouping), len(schema))
        for i in range(min_len):
            validate_grouping(grouping[i], schema[i], full_schema=full_schema, path=path + (i,))
    elif isinstance(schema, dict):
        SchemaTypeValidationError.check(grouping, full_schema, path, dict)

        # Only validate keys that exist in both grouping and schema
        for k in schema:
            if k in grouping:
                validate_grouping(
                    grouping[k], schema[k], full_schema=full_schema, path=path + (k,)
                )
    else:
        pass
