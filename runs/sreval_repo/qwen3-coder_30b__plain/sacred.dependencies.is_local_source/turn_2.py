def is_local_source(filename, modname, experiment_path):
    from pathlib import Path
    import os
    
    filename = Path(os.path.abspath(os.path.realpath(filename)))
    experiment_path = Path(os.path.abspath(os.path.realpath(experiment_path)))
    
    # Check if file is within experiment directory or its subdirectories
    try:
        rel_path = filename.relative_to(experiment_path)
        return True
    except ValueError:
        return False
