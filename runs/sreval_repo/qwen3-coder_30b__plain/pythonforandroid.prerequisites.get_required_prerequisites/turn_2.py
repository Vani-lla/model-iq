def get_required_prerequisites(platform="linux"):
    required_prerequisites = []
    
    # Get all prerequisite classes defined in the module
    for name, obj in globals().items():
        if isinstance(obj, type) and issubclass(obj, Prerequisite) and obj != Prerequisite:
            # Check if the prerequisite is mandatory for the given platform
            if hasattr(obj, 'mandatory') and isinstance(obj.mandatory, dict) and obj.mandatory.get(platform, False):
                # Instantiate the prerequisite class
                required_prerequisites.append(obj())
    
    return required_prerequisites
