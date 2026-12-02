def infer_positional_format_args(fstr):
    """
    Convert format strings containing anonymous positional arguments
    into format strings with explicitly numbered positional arguments.
    
    For example:
    - "{0} {1} {2}" -> "{0} {1} {2}" (already explicit)
    - "{} {} {}" -> "{0} {1} {2}" (anonymous to explicit)
    - "{0} {} {2}" -> "{0} {1} {2}" (mixed, convert anonymous)
    
    Args:
        fstr (str): The format string to process
        
    Returns:
        str: The format string with explicit positional arguments
    """
    # First, let's find all the format fields
    # We'll use a simple approach: replace anonymous {} with {0}, {1}, etc.
    
    # Keep track of how many anonymous placeholders we've seen
    anon_count = 0
    
    def replace_anon(match):
        nonlocal anon_count
        anon_count += 1
        return '{' + str(anon_count - 1) + '}'
    
    # This regex finds anonymous positional format arguments (just {})
    # but not escaped braces {{ or }}
    result = re.sub(r'(?<!{){(?!{)(?![^}]*})}(?!})', replace_anon, fstr)
    
    return result
