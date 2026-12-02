def load_extensions() -> List[ExtensionData]:
    installed_extensions = []

    for entry_point in pkg_resources.iter_entry_points("mopidy.ext"):
        logger.debug("Loading entry point: %s", entry_point)
        try:
            extension_class = entry_point.resolve()
        except Exception as e:
            logger.exception(
                f"Failed to load extension {entry_point.name}: {e}"
            )
            continue

        try:
            if not issubclass(extension_class, Extension):
                raise TypeError  # issubclass raises TypeError on non-class
        except TypeError:
            logger.error(
                "Entry point %s did not contain a valid extension" "class: %r",
                entry_point.name,
                extension_class,
            )
            continue

        try:
            extension = extension_class()
            # Ensure required extension attributes are present after try block
            _ = extension.dist_name
            _ = extension.ext_name
            _ = extension.version
        except Exception:
            logger.exception(
                "Setup of extension from entry point %s failed, "
                "ignoring extension.",
                entry_point.name,
            )
            continue

        # Create ExtensionData object with all required information
        config_schema = extension.get_config_schema()
        default_config = extension.get_default_config()
        command = extension.get_command()

        extension_data = ExtensionData(
            extension=extension,
            entry_point=entry_point,
            config_schema=config_schema,
            config_defaults=default_config,
            command=command
        )
        
        installed_extensions.append(extension_data)

        logger.debug(
            "Loaded extension: %s %s", extension.dist_name, extension.version
        )

    names = (ext.extension.ext_name for ext in installed_extensions)
    logger.debug("Discovered extensions: %s", ", ".join(names))
    return installed_extensions
