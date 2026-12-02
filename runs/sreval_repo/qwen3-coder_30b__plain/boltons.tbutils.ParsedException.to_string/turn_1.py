def to_string(self):
    """
    Format an exception and its traceback information into a string.
    
    Returns:
        str: A formatted string representation of the exception and traceback,
             similar to Python's standard exception formatting.
    """
    return self.get_formatted()
