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

        # Only include extensions that are valid subclasses of Extension
        if not issubclass(extension_class, Extension):
            logger.debug(
                "Skipping extension %s: not a subclass of Extension",
                extension_class
            )
            continue

        # Instantiate the extension class
        try:
            extension_instance = extension_class()
        except Exception as e:
            logger.exception(
                f"Failed to instantiate extension {entry_point.name}: {e}"
            )
            continue

        # Ensure the extension has required attributes
        required_attrs = ["dist_name", "ext_name", "version"]
        for attr in required_attrs:
            if not hasattr(extension_instance, attr):
                logger.debug(
                    "Skipping extension %s: missing required attribute %s",
                    extension_class,
                    attr
                )
                continue

        installed_extensions.append(extension_class)

        logger.debug(
            "Loaded extension: %s", extension_class
        )

    logger.debug("Discovered extensions: %s", ", ".join(str(ext) for ext in installed_extensions))
    return installed_extensions
