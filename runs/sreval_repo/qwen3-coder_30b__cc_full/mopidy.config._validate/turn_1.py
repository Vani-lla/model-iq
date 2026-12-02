def _validate(raw_config, schemas):
    # Get validated config
    errors = []
    validated_config = {}

    for schema in schemas:
        section_data = raw_config.get(schema.name, {})
        try:
            validated_config[schema.name] = schema.deserialize(section_data)
        except Exception as e:
            errors.append(f"Error validating [{schema.name}] section: {e}")

    return validated_config, errors
