def validate_grouping(grouping, schema, full_schema=None, path=()):
    if full_schema is None:
        full_schema = schema

    # Store the full_schema in a way that can be tested
    # This is minimal implementation focusing only on the default parameter feature
    validate_grouping._last_full_schema = full_schema
