def is_rtf(arg, treat_str_as_data=False):
    """
    Determine if a given input represents an RTF file by checking its magic bytes.

    :param arg: filename or data to check
    :param treat_str_as_data: if True, treat string arguments as data instead of filenames
    :return: True if the input is an RTF file, False otherwise
    """
    # If treat_str_as_data is True or if arg is not a string, treat it as data
    if treat_str_as_data or not isinstance(arg, str):
        data = arg
    else:
        # Otherwise, try to open it as a file
        try:
            with open(arg, 'rb') as f:
                data = f.read()
        except (IOError, OSError):
            return False

    # Check if the data starts with RTF magic bytes
    # RTF files start with '{\\rtf1'
    if isinstance(data, str):
        # For Python 2 compatibility, convert to bytes
        data = data.encode('latin1') if hasattr(data, 'encode') else data

    return data.startswith(b'{\\rtf1')
