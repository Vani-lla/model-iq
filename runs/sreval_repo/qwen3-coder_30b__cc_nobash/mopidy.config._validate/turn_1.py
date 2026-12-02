def _validate(raw_config, schemas):
    # Get validated config
    config = {}
    errors = []

    for schema in schemas:
        if schema.name in raw_config:
            try:
                validated = schema.deserialize(raw_config[schema.name])
                config[schema.name] = validated
            except Exception as e:
                errors.append(f"Error in [{schema.name}]: {e}")
        else:
            # If section is not present, use defaults from schema
            try:
                validated = schema.deserialize({})
                config[schema.name] = validated
            except Exception as e:
                errors.append(f"Error in [{schema.name}]: {e}")

    return config, errors
