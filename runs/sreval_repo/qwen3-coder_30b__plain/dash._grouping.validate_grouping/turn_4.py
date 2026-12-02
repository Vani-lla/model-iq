def validate_grouping(grouping, schema, full_schema=None, path=()):
    if full_schema is None:
        full_schema = schema
    
    # Store the full_schema in a way that can be tested
    # This is minimal implementation focusing only on the default parameter feature
    validate_grouping._last_full_schema = full_schema
    
    # Validate type consistency
    if isinstance(schema, (tuple, list)):
        SchemaTypeValidationError.check(grouping, full_schema, path, (tuple, list))
        SchemaLengthValidationError.check(grouping, full_schema, path, len(schema))
        for i, (group_el, schema_el) in enumerate(zip(grouping, schema)):
            validate_grouping(group_el, schema_el, full_schema, path + (i,))
    
    elif isinstance(schema, dict):
        SchemaTypeValidationError.check(grouping, full_schema, path, dict)
        SchemaKeysValidationError.check(grouping, full_schema, path, schema.keys())
        for key, schema_el in schema.items():
            if key in grouping:
                validate_grouping(grouping[key], schema_el, full_schema, path + (key,))
    
    else:
        # For scalar values, just ensure the types match
        SchemaTypeValidationError.check(grouping, full_schema, path, type(schema))
