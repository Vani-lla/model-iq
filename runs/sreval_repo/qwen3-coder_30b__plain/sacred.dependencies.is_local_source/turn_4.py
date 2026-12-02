def is_local_source(filename, modname, experiment_path):
    from pathlib import Path
    import os
    
    filename = Path(os.path.abspath(os.path.realpath(filename)))
    experiment_path = Path(os.path.abspath(os.path.realpath(experiment_path)))
    
    # Check if file is within experiment directory or its subdirectories
    try:
        rel_path = filename.relative_to(experiment_path)
        
        # Convert relative path to module notation
        module_parts = list(rel_path.parts)
        if module_parts[-1] in ["__init__.py", "__init__.pyc"]:
            # remove trailing __init__.py
            module_parts = module_parts[:-1]
        else:
            # remove file extension
            module_parts[-1], _ = os.path.splitext(module_parts[-1])
        
        # Convert to module name (dot-separated)
        computed_modname = ".".join(module_parts)
        
        # Check if computed module name matches provided modname
        if computed_modname == modname:
            return True
        
        # If relative path is shorter than module name, check reverse comparison
        # This handles cases where file represents __init__.py or similar at the end
        if len(module_parts) < len(modname.split('.')):
            # Get the suffix of modname that matches the length of module_parts
            suffix_parts = modname.split('.')[-len(module_parts):]
            return suffix_parts == module_parts
            
        return False
        
    except ValueError:
        return False
