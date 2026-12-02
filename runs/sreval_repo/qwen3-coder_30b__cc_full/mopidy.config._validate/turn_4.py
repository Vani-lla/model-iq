def _validate(raw_config, schemas):
    # Get validated config
    errors = {}
    validated_config = {}
    schema_names = {schema.name for schema in schemas}

    for schema in schemas:
        section_data = raw_config.get(schema.name, {})
        try:
            result = schema.deserialize(section_data)
            validated_config[schema.name] = result
        except Exception as e:
            errors[schema.name] = str(e)

    # Log warnings for unmatched sections
    for section_name in raw_config:
        if section_name not in schema_names:
            logger.warning(
                f"Config section [{section_name}] is not recognized and will be ignored"
            )

    return validated_config, errors
