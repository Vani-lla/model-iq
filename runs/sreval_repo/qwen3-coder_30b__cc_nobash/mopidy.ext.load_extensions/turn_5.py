def load_extensions() -> List[ExtensionData]:
    extensions = []
    for entry_point in pkg_resources.iter_entry_points("mopidy.ext"):
        try:
            extension_class = entry_point.load()
            if not isinstance(extension_class, type):
                logger.debug(
                    "Extension %s entry point does not point to a class, skipping.",
                    entry_point.name,
                )
                continue
            if not issubclass(extension_class, Extension):
                logger.debug(
                    "Extension %s does not extend Extension base class, skipping.",
                    entry_point.name,
                )
                continue

            extension = extension_class()

            # Ensure the extension has required attributes
            if not hasattr(extension, 'dist_name'):
                logger.debug(
                    "Extension %s missing dist_name attribute, skipping.",
                    entry_point.name,
                )
                continue
            if not hasattr(extension, 'ext_name'):
                logger.debug(
                    "Extension %s missing ext_name attribute, skipping.",
                    entry_point.name,
                )
                continue
            if not hasattr(extension, 'version'):
                logger.debug(
                    "Extension %s missing version attribute, skipping.",
                    entry_point.name,
                )
                continue

            config_schema = extension.get_config_schema()
            config_defaults = extension.get_default_config()

            extensions.append(
                ExtensionData(
                    extension=extension,
                    entry_point=entry_point,
                    config_schema=config_schema,
                    config_defaults=config_defaults,
                    command=extension.get_command(),
                )
            )
        except Exception:
            logger.exception("Loading extension %s failed.", entry_point.name)
    return extensions
