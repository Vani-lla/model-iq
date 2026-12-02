def _validate(raw_config, schemas):
    config = {}
    errors = {}
    for schema in schemas:
        values = raw_config.get(schema.name, {})
        result, error = schema.deserialize(values)
        if error:
            errors[schema.name] = error
        elif result is not None:  # Only add to config if deserialization was successful
            config[schema.name] = result

    return config, errors
