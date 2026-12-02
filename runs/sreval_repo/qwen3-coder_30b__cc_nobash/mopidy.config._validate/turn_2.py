def _validate(raw_config, schemas):
    # Get validated config
    config = {}
    errors = []

    # Create a set of schema names for quick lookup
    schema_names = {schema.name for schema in schemas}

    for section_name, section_data in raw_config.items():
        if section_name not in schema_names:
            logger.warning(
                f"Config section [{section_name}] is not recognized and will be ignored"
            )
            continue

        schema = next((s for s in schemas if s.name == section_name), None)
        if schema:
            try:
                validated = schema.deserialize(section_data)
                config[section_name] = validated
            except Exception as e:
                errors.append(f"Error in [{section_name}]: {e}")

    return config, errors
