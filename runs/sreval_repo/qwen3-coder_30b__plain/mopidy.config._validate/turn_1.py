def _validate(raw_config, schemas):
    # Get validated config
    config = {}
    errors = []

    for schema in schemas:
        section = schema.name
        if section not in raw_config:
            if isinstance(schema, MapConfigSchema):
                # Map schemas default to empty dict
                config[section] = {}
            continue

        section_config = raw_config[section]
        if not isinstance(section_config, Mapping):
            errors.append(f"Section [{section}] should be a dictionary")
            continue

        if isinstance(schema, MapConfigSchema):
            # Handle map schemas (like loglevels, logcolors)
            config[section] = {}
            for key, value in section_config.items():
                try:
                    config[section][key] = schema[key].parse(value)
                except Exception as e:
                    errors.append(f"Section [{section}] key '{key}': {e}")
        else:
            # Handle regular schemas
            config[section] = {}
            for key, value in section_config.items():
                if key not in schema:
                    # Handle deprecated keys
                    if any(isinstance(v, Deprecated) for v in schema.values()):
                        # Check if this is a deprecated key
                        found = False
                        for schema_key, schema_value in schema.items():
                            if isinstance(schema_value, Deprecated):
                                if schema_value.key == key:
                                    logger.debug(
                                        f"Deprecated config key '{key}' "
                                        f"in section [{section}]"
                                    )
                                    found = True
                                    break
                        if not found:
                            errors.append(
                                f"Unknown config key '{key}' in section [{section}]"
                            )
                    else:
                        errors.append(
                            f"Unknown config key '{key}' in section [{section}]"
                        )
                    continue

                try:
                    config[section][key] = schema[key].parse(value)
                except Exception as e:
                    errors.append(f"Section [{section}] key '{key}': {e}")

            # Check for missing required keys
            for key, value in schema.items():
                if not isinstance(value, Deprecated) and not value.optional:
                    if key not in section_config:
                        errors.append(
                            f"Required config key '{key}' missing from section [{section}]"
                        )

    return config, errors
