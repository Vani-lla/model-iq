def _validate(raw_config, schemas):
    config = {}
    errors = {}
    
    # Create a set of schema names for quick lookup
    schema_names = {schema.name for schema in schemas}
    
    for schema in schemas:
        values = raw_config.get(schema.name, {})
        result, error = schema.deserialize(values)
        if error:
            errors[schema.name] = error
        config[schema.name] = result
    
    # Check for unmatched sections and log warnings
    for section_name in raw_config:
        if section_name not in schema_names:
            logger.warning(
                f"Config file contains unknown section [{section_name}]; "
                f"this section will be ignored"
            )
    
    return config, errors
