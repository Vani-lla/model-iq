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

        installed_extensions.append(extension_class)

        logger.debug(
            "Loaded extension: %s", extension_class
        )

    logger.debug("Discovered extensions: %s", ", ".join(str(ext) for ext in installed_extensions))
    return installed_extensions
