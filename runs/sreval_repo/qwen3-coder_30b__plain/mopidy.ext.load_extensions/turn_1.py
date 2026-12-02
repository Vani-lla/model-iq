def load_extensions() -> List[ExtensionData]:
    """Return a list of all installed extensions found via the "mopidy.ext" entry points."""
    extensions = []
    
    for entry_point in pkg_resources.iter_entry_points("mopidy.ext"):
        try:
            extension_class = entry_point.load()
            
            # Skip if it's not an Extension subclass
            if not issubclass(extension_class, Extension):
                continue
                
            # Create instance to get extension data
            extension_instance = extension_class()
            
            # Get config schema and defaults
            config_schema = extension_instance.get_config_schema()
            config_defaults = extension_instance.get_default_config()
            
            # Get command if available
            command = extension_instance.get_command()
            
            extensions.append(
                ExtensionData(
                    extension=extension_instance,
                    entry_point=entry_point,
                    config_schema=config_schema,
                    config_defaults=config_defaults,
                    command=command,
                )
            )
        except Exception:
            logger.exception("Failed to load extension %s", entry_point.name)
    
    return extensions
